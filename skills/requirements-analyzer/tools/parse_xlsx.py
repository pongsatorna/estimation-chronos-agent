import pandas as pd
import json
import argparse
import os

def parse_excel(file_path):
    # Parses each sheet in the Excel file into a list of dictionaries
    try:
        xls = pd.ExcelFile(file_path)
        data = {}
        for sheet in xls.sheet_names:
            df = pd.read_excel(xls, sheet_name=sheet)
            # Handle NaNs
            df = df.fillna("")
            data[sheet] = df.to_dict(orient='records')
        return {"status": "success", "data": data}
    except Exception as e:
        return {"status": "error", "error": str(e)}

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Parse XLSX files into JSON")
    parser.add_argument("--file", required=True, help="Path to the Excel file")
    parser.add_argument("--out", required=True, help="Output JSON file path")
    args = parser.parse_args()

    if not os.path.exists(args.file):
        print(f"Error: {args.file} not found.")
        exit(1)

    parsed_data = parse_excel(args.file)
    with open(args.out, 'w') as f:
        json.dump(parsed_data, f, indent=2)
    
    if parsed_data["status"] == "success":
        print(f"Successfully parsed {args.file} to {args.out}")
    else:
        print(f"Failed to parse {args.file}: {parsed_data['error']}")
        exit(1)
