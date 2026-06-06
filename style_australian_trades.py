import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

# 1. Load the raw lead data
csv_file = "australian_trades_raw.csv"
output_excel = "B2B_Local_Trades_Leads_NSW.xlsx"

df = pd.read_csv(csv_file)

# 2. Initialize openpyxl Workbook
wb = Workbook()
ws = wb.active
ws.title = "B2B Trade Leads"

# 3. Add column headers and data rows
headers = list(df.columns)
ws.append(headers)

for row in df.itertuples(index=False):
    ws.append(list(row))

# 4. Define premium styling presets
navy_fill = PatternFill(start_color="002060", end_color="002060", fill_type="solid")
white_bold_font = Font(name="Calibri", size=11, bold=True, color="FFFFFF")
zebra_fill = PatternFill(start_color="F2F5F9", end_color="F2F5F9", fill_type="solid")
center_align = Alignment(horizontal="center", vertical="center")
left_align = Alignment(horizontal="left", vertical="center")

# 5. Apply formatting across rows and columns
for row_idx, row in enumerate(ws.iter_rows(min_row=1, max_row=ws.max_row, min_col=1, max_col=ws.max_column), start=1):
    for cell in row:
        if row_idx == 1:
            # Header row layout
            cell.fill = navy_fill
            cell.font = white_bold_font
            cell.alignment = center_align
        else:
            # Data row layout
            cell.alignment = left_align
            # Apply zebra striping to alternating rows
            if row_idx % 2 == 0:
                cell.fill = zebra_fill

# 6. Dynamically set column widths to prevent text clipping
for col in ws.columns:
    max_len = max(len(str(cell.value or '')) for cell in col)
    col_letter = get_column_letter(col[0].column)
    ws.column_dimensions[col_letter].width = max(max_len + 4, 15)

# 7. Save the polished product
wb.save(output_excel)
print("✨ Premium portfolio asset 'B2B_Local_Trades_Leads_NSW.xlsx' created successfully!")