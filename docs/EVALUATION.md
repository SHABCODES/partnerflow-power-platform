# Evaluation: rules-based scoring

Run: `python scoring/score_rules.py` from the repo root. Reads `data/leads_labeled.csv`, writes `data/leads_scored.csv`.

## Setup
- 60 synthetic leads (`data/leads_seed.csv`), 8 of them deliberate edge cases.
- Reference tiers (`my_tier`) come from a four-question checklist (can they buy or resell, budget of 50k EUR or more, timeline of 6 months or less, specific use case). A = all four, B = two or three, C = zero or one. The checklist was drafted with Claude's help. It is a judgment-based baseline, not real conversion data.
- The scoring rules are the point table in `ai/qualification_prompt.md`. Tiers: 70 or more = A, 40 to 69 = B, below 40 = C.

## Results (measured)
- Rules tier matches the checklist label on **49 of 60 leads (82%)**.
- Within one tier on 60 of 60.
- Rules tiers: A 27, B 27, C 6. Checklist tiers: A 18, B 36, C 6.
- The 11 disagreements are mostly the rules scoring a lead A where the checklist says B (9 of 11), because the rules give points for company size and for budget at 400k or more where the checklist does not.
- Routing on the edge cases behaved as designed: 2 rejected (invalid email, missing use case), 1 duplicate sent to manual review, 1 competitor note sent to manual review, 3 leads over EUR 1M flagged for two approvals.

## Limits
- Both sides use similar signals, so the 82% agreement is not independent validation.
- Synthetic data only. Nothing here predicts real conversion.
- The LLM scoring step and the Power Platform build are designed (see `docs/BUILD_GUIDE.md`), not built or tested.
