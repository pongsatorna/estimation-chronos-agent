---
name: requirements-analyzer
description: Parses unstructured raw requirements from the inbox into a logical work breakdown.
---

# Requirements Analyzer Playbook

This playbook parses complex file formats from the `./inbox/` into a structured JSON representation for effort estimation.

## 1. Environmental Scan & Pre-flight Check
- Verify that the `./inbox/` directory exists.
- Verify that a context file (e.g., `context.md` or `context.txt`) exists in `./inbox/` outlining the purpose of each file.
- Ensure dependencies are installed: `pip install -r skills/requirements-analyzer/requirements.txt`

## 2. Deterministic Execution
To analyze the requirements, follow these steps:
1. **Read Context:** Use native tools to read the context file in `./inbox/`.
2. **Process Files:** Iterate over the files defined in the context:
   - For `.xlsx` files: Run `python skills/requirements-analyzer/tools/parse_xlsx.py --file <path_to_xlsx> --out xlsx_parsed.json`.
   - For `.docx`, `.pptx`, or images: Use your native reading and vision capabilities to extract the logical epics, modules, and tasks.
   - **CRUCIAL:** You MUST use deterministic compute tools (like `parse_xlsx.py` or new scripts you write in `tools/`) to parse data out of raw files before synthesizing.
3. **Synthesize:** Compile all the parsed data into a unified, structured JSON representation of the work breakdown. Save it as `work_breakdown.json` in the workspace root.

## 3. Semantic Validation
- Check if `work_breakdown.json` exists in the workspace.
- Verify that the JSON contains a logical breakdown (e.g., arrays of `modules`, `epics`, and `tasks`).

## 4. Final Handover
Summarize the modules and tasks identified, and explicitly hand control back to the Master Orchestrator, indicating that `work_breakdown.json` is ready for the `manday-estimator`.
