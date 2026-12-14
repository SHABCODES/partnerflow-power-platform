"""Generate 60 synthetic partner leads for PartnerFlow. All names are fictional."""
import csv
import random
from datetime import date, timedelta

random.seed(42)

SEGMENTS = {
    "System Integrator": 0.30,
    "Distributor": 0.15,
    "Technology Partner": 0.20,
    "End Customer": 0.25,
    "Research Institute": 0.10,
}
REGIONS = ["DACH", "France", "Italy", "Spain", "Nordics", "UK", "India", "North America"]
SOURCES = ["Trade Fair", "Website Form", "Referral", "LinkedIn", "Inbound Email", "Webinar"]
USE_CASES = [
    "Palletizing and end-of-line packaging",
    "Machine tending for CNC cells",
    "Lab automation and sample handling",
    "Warehouse picking and sorting",
    "Quality inspection with vision",
    "Assembly of small electronic parts",
    "Service robot pilot for retail",
    "Not sure yet, exploring options",
]
PREFIX = ["Nord", "Alpen", "Rhein", "Terra", "Volta", "Kappa", "Helix", "Orbit", "Delta", "Mosaic",
          "Fjord", "Lumen", "Vertex", "Aurora", "Pylon", "Cobalt", "Zenith", "Atlas", "Quanta", "Brisa"]
SUFFIX = ["Systems", "Automation", "Robotics GmbH", "Integration", "Logistics", "Labs", "Engineering",
          "Industrial", "Solutions", "Technik"]
FIRST = ["Anna", "Lukas", "Marta", "Pierre", "Sofia", "Jonas", "Elena", "Ravi", "Hannah", "Marco",
         "Ines", "Tomas", "Greta", "Arjun", "Clara"]
LAST = ["Weber", "Rossi", "Martin", "Lindqvist", "Garcia", "Schmidt", "Bianchi", "Patel", "Novak",
        "Dubois", "Keller", "Moreno", "Berg", "Iyer", "Fischer"]

rows = []
used = set()
today = date(2026, 12, 14)

for i in range(1, 61):
    while True:
        company = f"{random.choice(PREFIX)} {random.choice(SUFFIX)}"
        if company not in used:
            used.add(company)
            break
    seg = random.choices(list(SEGMENTS), weights=list(SEGMENTS.values()))[0]
    first, last = random.choice(FIRST), random.choice(LAST)
    domain = company.lower().replace(" ", "").replace("gmbh", "") + ".example"
    rows.append({
        "lead_id": f"L{i:03d}",
        "company": company,
        "contact_name": f"{first} {last}",
        "contact_email": f"{first.lower()}.{last.lower()}@{domain}",
        "segment": seg,
        "region": random.choice(REGIONS),
        "source": random.choice(SOURCES),
        "employees": random.choice([8, 25, 60, 120, 300, 800, 2500, 9000]),
        "annual_robot_budget_eur": random.choices([0, 20000, 50000, 120000, 400000, 1500000], weights=[15, 20, 25, 20, 15, 5])[0],
        "use_case": random.choice(USE_CASES),
        "timeline_months": random.choice([1, 3, 6, 12, 24]),
        "submitted_on": (today - timedelta(days=random.randint(0, 45))).isoformat(),
        "notes": "",
    })

# Hand-written edge cases so tests are meaningful, not random.
edge = {
    "L001": dict(company="Nord Automation", segment="System Integrator", employees=300,
                 annual_robot_budget_eur=400000, timeline_months=3,
                 use_case="Palletizing and end-of-line packaging", notes="Hot lead, already integrates 2 other cobot brands"),
    "L002": dict(segment="End Customer", annual_robot_budget_eur=0, timeline_months=24,
                 use_case="Not sure yet, exploring options", notes="Student project"),
    "L003": dict(contact_email="not-an-email", notes="DATA ERROR: invalid email, must be rejected by validation"),
    "L004": dict(notes="DUPLICATE of L005 company name, must be flagged"),
    "L005": dict(notes="DUPLICATE of L004 company name, must be flagged"),
    "L006": dict(segment="Distributor", annual_robot_budget_eur=1500000, employees=9000, timeline_months=1,
                 notes="Over EUR 1M, needs second approver (director)"),
    "L007": dict(notes="Competitor employee asking for pricing, route to manual review"),
    "L008": dict(use_case="", notes="DATA ERROR: use case missing"),
}
for r in rows:
    if r["lead_id"] in edge:
        r.update(edge[r["lead_id"]])
rows[3]["company"] = rows[4]["company"]  # make L004 and L005 true duplicates

out = "/home/claude/partnerflow/data/leads_seed.csv"
with open(out, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    w.writeheader()
    w.writerows(rows)
print("wrote", len(rows), "rows to", out)
