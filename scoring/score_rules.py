"""Rules-based lead scoring for PartnerFlow.

Implements the scoring table in ai/qualification_prompt.md and compares the
resulting tiers with the checklist-based labels in data/leads_labeled.csv.
Run from the repo root: python scoring/score_rules.py
"""
import csv
import re
from collections import Counter

SEGMENT_POINTS = {
    "System Integrator": 25,
    "Distributor": 15,
    "Technology Partner": 15,
    "End Customer": 10,
    "Research Institute": 5,
}
EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def score(lead):
    pts = SEGMENT_POINTS.get(lead["segment"], 0)
    budget = int(lead["annual_robot_budget_eur"])
    if budget >= 400_000:
        pts += 30
    elif budget >= 50_000:
        pts += 20
    elif budget >= 1:
        pts += 8
    months = int(lead["timeline_months"])
    if months <= 3:
        pts += 20
    elif months <= 6:
        pts += 12
    elif months <= 12:
        pts += 6
    use_case = lead["use_case"].strip()
    if use_case and not use_case.lower().startswith("not sure"):
        pts += 15
    if int(lead["employees"]) >= 120:
        pts += 10
    return min(pts, 100)


def tier(points):
    return "A" if points >= 70 else "B" if points >= 40 else "C"


def route(lead, seen_companies):
    """Deterministic routing, independent of any AI score."""
    if not EMAIL_RE.match(lead["contact_email"]) or not lead["use_case"].strip():
        return "Rejected"
    if lead["company"] in seen_companies:
        return "Manual Review (duplicate)"
    if "competitor" in lead["notes"].lower():
        return "Manual Review"
    if int(lead["annual_robot_budget_eur"]) > 1_000_000:
        return "Two approvals"
    return "One approval"


def main():
    with open("data/leads_labeled.csv", encoding="utf-8") as f:
        leads = list(csv.DictReader(f))
    seen, results = set(), []
    for lead in leads:
        pts = score(lead)
        results.append((lead, pts, tier(pts), route(lead, seen)))
        seen.add(lead["company"])

    match = sum(1 for lead, _, t, _ in results if t == lead["my_tier"])
    within_one = sum(1 for lead, _, t, _ in results
                     if abs("ABC".index(t) - "ABC".index(lead["my_tier"])) <= 1)
    print(f"Leads scored: {len(results)}")
    print(f"Rules tier matches checklist label: {match}/{len(results)} ({match/len(results):.0%})")
    print(f"Within one tier: {within_one}/{len(results)}")
    print("Rules tiers:", dict(Counter(t for _, _, t, _ in results)))
    print("Checklist tiers:", dict(Counter(l["my_tier"] for l, _, _, _ in results)))
    print("Routing:", dict(Counter(r for _, _, _, r in results)))
    print("Disagreements (id, rules, label, points):")
    for lead, pts, t, _ in results:
        if t != lead["my_tier"]:
            print(f"  {lead['lead_id']}: rules={t} label={lead['my_tier']} pts={pts}")

    with open("data/leads_scored.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["lead_id", "company", "rules_score", "rules_tier", "my_tier", "route"])
        for lead, pts, t, r in results:
            w.writerow([lead["lead_id"], lead["company"], pts, t, lead["my_tier"], r])


if __name__ == "__main__":
    main()
