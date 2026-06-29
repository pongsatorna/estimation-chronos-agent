# Estimation Chronos Plugin

A deterministic Gemini Agent plugin for automated software manday and cost estimation. 
This plugin adheres to the `agent-craft` architecture, utilizing strict Master Orchestration and composable Layer 3 sub-skills to prevent hallucination and guarantee reliable outputs.

## Architecture

The plugin is broken down into a 4-phase Master Orchestrator workflow:
- **Phase 0 (Initialization):** Gathers your desired estimation mode (T-Shirt Size vs Detailed Manday) and your Rate Card.
- **Phase 1 (Requirements Analyzer):** Ingests raw inputs from the `./inbox/` directory and parses them into a structured JSON work breakdown.
- **Phase 2 (Manday Estimator):** Estimates effort and calculates exact costs based on your preferences.
- **Phase 3 (Report Generator):** Injects the structured data into a professional Word (`.docx`) template.

## Installation

You can install this skill directly via your agentic system's plugin manager:
```bash
agy plugin install https://github.com/pongsatorna/estimation-chronos-agent
```

## Usage Guide

To use this agent effectively, you must strictly follow the input rules below.

### 1. Create the Inbox
Create a folder named `inbox` in your workspace root:
```bash
mkdir inbox
```

### 2. Prepare Raw Requirements
Place all your raw requirement artifacts inside the `./inbox/` directory. The agent can ingest:
- **Documents:** `.docx`, `.pptx`, `.pdf`
- **Spreadsheets:** `.xlsx`, `.csv` (Parsed deterministically via Layer 3 tools)
- **Visuals:** Figma exports, UI Screenshots (`.png`, `.jpeg`)
- **Specs:** OpenAPI specs, JSON, Markdown

### 3. Create the Mandatory Context File (Crucial)
You **MUST** include a "context file" (e.g., `context.md` or `context.txt`) in the `./inbox/` directory.
This file serves as a manifest for the agent, explicitly mapping every uploaded file to its purpose.

**Example `inbox/context.md`:**
```markdown
Here is the context for the files in this inbox to be estimated:
- `tt.xlsx`: Contains the detailed API specifications.
- `requirement.pptx`: Contains the high-level business requirements and epic breakdown.
- `ui_login.png`: The visual design for the login screen.
- `architecture_diagram.pdf`: Outlines the backend infrastructure.
```
*Note: The agent will scan this context file first to understand the inputs before triggering deterministic parsers.*

### 4. Trigger the Agent
Simply ask your agent to begin the estimation process using the `estimation-chronos` skill:
> "Please run the estimation-chronos skill on my inbox files."

The agent will pause and ask you for your Rate Card and Output Preference (T-Shirt vs. Detailed) before proceeding to generate your final `.docx` report!
