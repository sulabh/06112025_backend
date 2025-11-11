import openpyxl

# Load the workbook
wb = openpyxl.load_workbook('data.xlsx')

# Check each sheet
required_sheets = {
    'Parameters': ['serial_number', 'parameter_code', 'parameter_label'],
    'Quizzes': ['serial_number', 'question'],
    'Options': ['quiz_serial_number', 'order', 'text'],
    'OptionParameterValues': ['quiz_serial_number', 'option_order', 'parameter_code', 'value']
}

print("Checking Excel file format...")
for sheet_name, required_cols in required_sheets.items():
    if sheet_name in wb.sheetnames:
        sheet = wb[sheet_name]
        headers = [cell.value for cell in sheet[1]]  # First row
        print(f"\nSheet '{sheet_name}':")
        print(f"  Headers: {headers}")
        if headers == required_cols:
            print("  ✓ Format correct")
        else:
            print(f"  ✗ Format incorrect. Expected: {required_cols}")
    else:
        print(f"\nSheet '{sheet_name}': Missing")

print("\nDone.")