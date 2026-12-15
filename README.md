# PartnerFlow: AI-assisted partner lead intake on the Microsoft Power Platform

A personal portfolio project. It automates the front of a revenue funnel for a partner-driven robotics business: intake, qualification, approval routing, notification, and funnel reporting. All data is synthetic. It runs in a development or trial environment, not production, and makes no claim of real business impact.

**Status:** Designed. Rules-based scoring script and evaluation done in Python (see `docs/EVALUATION.md`). Power Platform build (Dataverse, Power Apps, Power Automate, Power BI): planned, not started. Update this line when work begins.

## What it does

1. A partner or sales rep submits a lead in a Power Apps canvas app.
2. A Power Automate cloud flow validates it, checks for duplicates, scores it (rules, then an LLM rationale), and routes it.
3. Approvers get an Adaptive Card in Teams (or an email) and approve or reject. Leads over EUR 1M need a second approver.
4. Every step writes to Dataverse, including an audit log row.
5. A scheduled flow reminds approvers when a lead waits more than 48 hours.
6. A Power BI report shows funnel, tier mix, time to decision, and AI vs rules agreement.

## Architecture

```
 Canvas app (intake + review queue)
        |
        v  (Power Apps trigger)
 Flow 1: Intake & Qualify  --->  Dataverse (Lead, Approval, AuditLog)
        |                              ^
        |-- validate / dedupe          |
        |-- rules score + LLM score    |
        |-- Start and wait for approval|
        v                              |
 Teams / Outlook notification          |
                                       |
 Flow 2: SLA reminder (scheduled, 48h) |
 Flow 3: Error handler (scoped, writes AuditLog)
                                       |
 Power BI (DirectQuery or Import on Dataverse)
```

## Repo layout

```
partnerflow/
  README.md
  docs/BUILD_GUIDE.md        step by step build
  ai/qualification_prompt.md scoring rules, LLM prompt, evaluation plan
  data/generate_seed.py      makes the synthetic dataset
  data/leads_seed.csv        60 leads incl. 8 deliberate edge cases
  solution/                  exported Power Platform solution (you add this)
  powerbi/                   .pbix and screenshots (you add this)
  media/                     demo video, screenshots (you add this)
```

## Limitations (keep this section, it is a strength)

- Synthetic data only. Scores are not validated against real conversion outcomes.
- Built in a non-production environment.
- Add here anything that did not work.
