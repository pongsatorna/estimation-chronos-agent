# Estimation Chronos Plugin

A Gemini Agent plugin for software manday and cost estimation.

## Important: Input Requirements
To use this agent effectively, you must prepare an `./inbox/` directory within your workspace. 
All raw requirements (e.g., `.docx`, `.pptx`, `.xlsx`, UI screens, API specs) must be placed inside the `./inbox/` directory.

**Crucially, you MUST include a "context file" (e.g., `context.md` or `context.txt`) in the `./inbox/` directory.**
This context file must explicitly map every file in the inbox to its purpose. For example:
- `tt.xlsx` is the API spec.
- `requirement.pptx` is the requirements brief.
- `ui_login.png` is the login screen design.

The agent will scan this context file to understand the inputs before using Layer 3 compute tools to parse them into structured JSON.
