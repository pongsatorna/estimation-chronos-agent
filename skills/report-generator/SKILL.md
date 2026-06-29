---
name: report-generator
description: Compiles final estimations into a professional deliverable document.
---

# Report Generator Playbook

This playbook takes the calculated estimations and generates a formatted `.docx` file using the company template.

## 1. Environmental Scan & Pre-flight Check
- Verify that `estimation_results.json` exists in the workspace.
- Verify that `skills/report-generator/resources/template.docx` exists.
- Ensure dependencies are installed: `pip install -r skills/report-generator/requirements.txt`

## 2. Deterministic Execution
Run the Layer 3 Python script to inject the JSON data into the Word document template.

```bash
python skills/report-generator/tools/generate_docx.py --input estimation_results.json --template skills/report-generator/resources/template.docx --output final_estimation_report.docx
```

## 3. Semantic Validation
- Check if `final_estimation_report.docx` was successfully created in the workspace.
- Check the output logs of the `generate_docx.py` script to ensure no rendering errors occurred.

## 4. Final Handover
Summarize the successful generation of the report, noting its file path (`final_estimation_report.docx`), and hand control back to the Master Orchestrator for the final summary.
