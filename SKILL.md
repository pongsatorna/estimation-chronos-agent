---
name: estimation-chronos
description: Master Orchestrator for analyzing software requirements and generating manday/cost estimations.
---

# Estimation Chronos: Master Orchestrator

This is the Master Orchestrator for the estimation process. Follow the phases strictly. Do not hallucinate logic; rely on the deterministic sub-skills.

## Phase 0: Initialization & Input Gathering
**Goal:** Gather the user's preferred estimation mode and rate card.
**Action:** Explicitly ask the user:
1. "Which output format do you need for the estimation: T-Shirt Size or Detailed Manday per row?"
2. "Please provide the Rate Card (e.g., Cost per Developer day, Cost per QA day, etc.)."
**Verification Gate (🛑):** Do not proceed to Phase 1 until the user has provided both the output format preference and the rate card.

## Phase 1: Requirements Analysis
**Goal:** Parse unstructured user input in `./inbox/` into a logical breakdown.
**Condition:** The user has provided the rate card, selected the output format, and placed their requirement files along with a 'context file' in the `./inbox/` directory.
**Action:** Invoke the `requirements-analyzer` sub-skill.
**Goal Output:** A unified, structured work breakdown (JSON format) saved to the workspace (e.g., `work_breakdown.json`).
**Verification Gate (🛑):** Verify that the `requirements-analyzer` has successfully produced a valid JSON file containing the structured work breakdown.

## Phase 2: Manday Estimation
**Goal:** Assign effort and calculate costs based on the structured breakdown.
**Condition:** `work_breakdown.json` exists.
**Action:** Invoke the `manday-estimator` sub-skill, passing the chosen output format and the rate card from Phase 0.
**Goal Output:** Structured estimation data in JSON format mapping tasks/features to effort and costs (e.g., `estimation_results.json`).
**Verification Gate (🛑):** Verify that `estimation_results.json` exists and matches the user's requested output format (T-Shirt size or Detailed Manday).

## Phase 3: Report Generation
**Goal:** Compile the final estimations into a professional deliverable document.
**Condition:** `estimation_results.json` exists.
**Action:** Invoke the `report-generator` sub-skill.
**Goal Output:** A formatted `.docx` file saved to the user's workspace using the provided template.
**Verification Gate (🛑):** Verify that the `.docx` file has been successfully generated and saved. Hand control back to the user with a summary of the generated file.
