"""
Convert kindle_bestsellers_dataset.csv to a formatted Excel file (.xlsx)
"""
import csv
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
import os

# Read CSV
script_dir = os.path.dirname(os.path.abspath(__file__))
csv_path = os.path.join(script_dir, "kindle_bestsellers_dataset.csv")

rows = []
with open(csv_path, "r", encoding="utf-8") as f:
    reader = csv.reader(f)
    for row in reader:
        rows.append(row)

headers = rows[0]
data = rows[1:]

# Create workbook
wb = Workbook()
ws = wb.active
ws.title = "Kindle Bestsellers"

# Styles
header_font = Font(name='Calibri', bold=True, color='FFFFFF', size=11)
header_fill = PatternFill(start_color='1A1A2E', end_color='1A1A2E', fill_type='solid')
data_font = Font(name='Calibri', size=10)
alt_fill = PatternFill(start_color='F5F5FA', end_color='F5F5FA', fill_type='solid')
thin_border = Border(
    left=Side(style='thin', color='DDDDDD'),
    right=Side(style='thin', color='DDDDDD'),
    top=Side(style='thin', color='DDDDDD'),
    bottom=Side(style='thin', color='DDDDDD')
)

# Column widths
col_widths = [6, 55, 18, 8, 15, 8, 50, 60, 22, 15]

# Write headers
for col_idx, header in enumerate(headers, 1):
    cell = ws.cell(row=1, column=col_idx, value=header)
    cell.font = header_font
    cell.fill = header_fill
    cell.alignment = Alignment(horizontal='center', vertical='center', wrap_text=True)
    cell.border = thin_border
    ws.column_dimensions[get_column_letter(col_idx)].width = col_widths[col_idx-1] if col_idx-1 < len(col_widths) else 15

# Write data
for row_idx, row_data in enumerate(data, 2):
    for col_idx, value in enumerate(row_data, 1):
        cell = ws.cell(row=row_idx, column=col_idx, value=value)
        cell.font = data_font
        cell.border = thin_border
        cell.alignment = Alignment(vertical='top', wrap_text=True)
        
        # Alternate row colors
        if row_idx % 2 == 0:
            cell.fill = alt_fill
        
        # Numeric columns: Rank, Rating, Reviews  
        if col_idx == 1:  # Rank
            try:
                cell.value = int(value)
                cell.alignment = Alignment(horizontal='center', vertical='top')
            except:
                pass
        elif col_idx == 4:  # Rating
            try:
                cell.value = float(value)
                cell.alignment = Alignment(horizontal='center', vertical='top')
                cell.number_format = '0.0'
            except:
                pass
        elif col_idx == 5:  # Reviews
            try:
                cell.value = int(value)
                cell.number_format = '#,##0'
                cell.alignment = Alignment(horizontal='right', vertical='top')
            except:
                pass

# Freeze top row
ws.freeze_panes = 'A2'

# Auto-filter
ws.auto_filter.ref = f"A1:{get_column_letter(len(headers))}{len(data)+1}"

# Set row height for header
ws.row_dimensions[1].height = 30

# Save
output_path = os.path.join(script_dir, "Kindle_Bestsellers_Dataset.xlsx")
wb.save(output_path)
print(f"✅ Excel file saved: {output_path}")
print(f"   Rows: {len(data)}, Columns: {len(headers)}")
