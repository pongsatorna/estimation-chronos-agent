---
name: manday-estimator
description: Assigns effort and calculates costs for the structured work breakdown based on user preferences and rate cards.
---

# Manday Estimator Playbook

This playbook calculates effort and costs using the work breakdown from the previous phase.

## 1. Environmental Scan & Pre-flight Check
- Verify that `work_breakdown.json` exists in the workspace root.
- Verify that the Master Orchestrator has provided:
  - The Output Preference (T-Shirt Size vs. Detailed Manday).
  - The Rate Card (Cost per Developer, QA, PM, etc.).

## 2. Deterministic Execution
Use your native tools to read `work_breakdown.json` and perform the estimation.

**Estimation Logic:**
1. **If Output Preference is "T-Shirt Size":**
   - Estimate each Feature/Epic as S, M, L, or XL.
   - Use an internal mapping to determine the total mandays (e.g., S = 2 days, M = 5 days, L = 10 days, XL = 20 days).
   - Multiply the derived mandays by the provided Rate Card to calculate the total cost per Epic.
2. **If Output Preference is "Detailed Manday":**
   - For every single task, estimate the mandays required for each role (Dev, QA, etc.).
   - Multiply the mandays per role by the provided Rate Card to calculate the exact cost per task.

**Output Generation:**
Synthesize your calculations and generate `estimation_results.json` in the workspace root. The JSON MUST contain:
- The list of epics/tasks with their assigned effort (Mandays or T-Shirt size).
- The calculated cost per item based on the rate card.
- A total summary of effort and cost.

## 3. Semantic Validation
- Check if `estimation_results.json` exists in the workspace.
- Verify the JSON structure is valid and includes the required cost calculations.

## 4. Final Handover
Summarize the total estimated cost and mandays. Explicitly hand control back to the Master Orchestrator for the final phase (Report Generation).
