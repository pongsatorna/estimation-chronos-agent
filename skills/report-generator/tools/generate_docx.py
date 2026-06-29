import json
import argparse
import os
from docxtpl import DocxTemplate

def generate_report(json_path, template_path, output_path):
    # Load estimation data
    with open(json_path, 'r') as f:
        data = json.load(f)
    
    # Load template
    doc = DocxTemplate(template_path)
    
    # Render context
    # This expects the template to have Jinja-style tags matching the JSON keys
    doc.render(data)
    doc.save(output_path)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generate Docx from JSON")
    parser.add_argument("--input", required=True, help="Input JSON file")
    parser.add_argument("--template", required=True, help="Template Docx file")
    parser.add_argument("--output", required=True, help="Output Docx file")
    args = parser.parse_args()

    if not os.path.exists(args.input):
        print(f"Error: Input JSON {args.input} not found.")
        exit(1)
    if not os.path.exists(args.template):
        print(f"Error: Template {args.template} not found.")
        exit(1)

    try:
        generate_report(args.input, args.template, args.output)
        print(f"Report generated successfully: {args.output}")
    except Exception as e:
        print(f"Error generating report: {str(e)}")
        exit(1)
