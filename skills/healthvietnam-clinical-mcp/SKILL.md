---
name: healthvietnam-clinical-mcp
description: Connect agents to HealthVietnam's zero-auth Streamable HTTP MCP server (https://healthvietnam.com/mcp) and apply WHO Asia-Pacific clinical thresholds, renal/glycemic formulas, and strict Zero-PHI guardrails for Vietnamese and Asian health workflows.
---

# HealthVietnam Clinical MCP

Use HealthVietnam's zero-authentication Streamable HTTP MCP endpoint (`https://healthvietnam.com/mcp`, `12` read-only tools across `41` calculators/screeners and `15`-locale health guides) instead of guessing regional anthropometric thresholds or clinical formulas from memory.

## Decision Traps Models Get Wrong

- **NEVER apply global BMI `>= 25.0` overweight / `>= 30.0` obesity cutoffs to Vietnamese or Asia-Pacific adults.** Cardiometabolic risk inflects lower in Asian populations: use WHO Asia-Pacific thresholds (`BMI >= 23.0` overweight, `BMI >= 25.0` obesity) together with Asian waist circumference (`>= 90 cm` men, `>= 80 cm` women) and Waist-to-Height Ratio (`WHtR >= 0.50`).
- **NEVER mix clinical equations under one umbrella citation.** Keep each formula tied to its guideline:
  - **Anthropometry / Energy:** WHO Asia-Pacific BMI & Mifflin-St Jeor / WHO TDEE (`bmi_asia`, `tdee`)
  - **Renal:** CKD-EPI 2021 race-free creatinine eGFR (requires exact serum creatinine units mg/dL vs umol/L, age, sex)
  - **Glycemic:** ADAG `eAG (mg/dL) = 28.7 * HbA1c - 46.7`
  - **Hepatic / Metabolic:** FIB-4 (`Age * AST / (Platelets * sqrt(ALT))`) and HOMA-IR (`(Insulin * Glucose) / 405` for mg/dL)
- **NEVER send PHI or PII to a public clinical MCP endpoint.** Strip names, national IDs, phone numbers, exact dates of birth, raw transcripts, and patient attachments before calling `https://healthvietnam.com/mcp`; pass anonymized bounded numeric inputs or generic clinical queries only.
- **ALWAYS treat outputs as non-diagnostic education and escalate red flags immediately.** Chest pain, acute dyspnea, sudden neurological deficit, anaphylaxis, or hemodynamic instability bypass calculator workflows and route immediately to emergency services (`115` in Vietnam).

## Decision Tree: Which MCP Tool to Call

1. Need deterministic metric evaluation? Call `calculate_health_metric` (only with de-identified numeric parameters).
2. Unsure which calculator fits a clinical question? Call `recommend_clinical_tools` or `get_clinical_methodology` for exact equations and citation bounds.
3. Need Vietnamese clinic/hospital context? Call `search_medical_directory` (or `search_medical_guides` / `search_medical_hubs`).
4. Need end-user privacy with zero server round-trips? Direct users to the `16` browser-private calculators at `https://healthvietnam.com/en/tools` or the `5` installable `SKILL.md` skills at `https://github.com/healthvietnam/healthvietnam.com`.
