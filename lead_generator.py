import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils.dataframe import dataframe_to_rows

# 1. GERMAN DOCTORS SAMPLE DATA
# Clean dictionary mapping the target structural columns
sample_data = {
    "Practice Name": [
        "Zahnarztpraxis Dr. med. dent. Müller",
        "Gemeinschaftspraxis Ärzte am Tor",
        "Kinderarzt Dr. Stefan Schmidt",
        "Zahnärzte am Carlsplatz",
        "Praxis für Allgemeinmedizin Dr. Wagner"
    ],
    "Category": ["Zahnärzte", "Ärzte", "Ärzte", "Zahnärzte", "Ärzte"],
    "Phone": [
        "+49 30 1234567", 
        "+49 40 7654321", 
        "+49 89 9876543", 
        "+49 211 456789", 
        "+49 69 321654"
    ],
    "Email": [
        "info@mueller-zahnarzt-berlin.de",
        "kontakt@aerzte-am-tor.de",
        "praxis@dr-schmidt-kinderarzt.de",
        "service@zahnaerzte-carlsplatz.de",
        "dr.wagner@allgemeinmedizin-ffm.de"
    ],
    "Region": ["Berlin", "Hamburg", "München", "Düsseldorf", "Frankfurt"]
}

# Load the dictionary layout into a structured Pandas DataFrame
df = pd.DataFrame(sample_data)

# 2. INITIALIZE EXCEL WORKBOOK VIA OPENPYXL
wb = Workbook()
ws = wb.active
ws.title = "DE_Medical_Leads"

# Crucial: Explicitly turn on gridlines so the sheet looks structurally sound
ws.views.sheetView[0].showGridLines = True

# Append data rows directly from the DataFrame
for r in dataframe_to_rows(df, index=False, header=True):
    ws.append(r)

# 3. HIGH-END CORPORATE STYLE DEFINITIONS
font_header = Font(name="Segoe UI", size=11, bold=True, color="FFFFFF")
font_body = Font(name="Segoe UI", size=10, color="333333")

# Deep Navy Blue accent theme for premium presentation
fill_header = PatternFill(start_color="1B365D", end_color="1B365D", fill_type="solid")
fill_zebra = PatternFill(start_color="F8FAFC", end_color="F8FAFC", fill_type="solid")

align_center = Alignment(horizontal="center", vertical="center")
align_left = Alignment(horizontal="left", vertical="center")

# Subtle grey border lines to replace harsh default black lines
thin_border_side = Side(border_style="thin", color="E2E8F0")
border_cell = Border(left=thin_border_side, right=thin_border_side, top=thin_border_side, bottom=thin_border_side)

# Give header row extra breathing height
ws.row_dimensions[1].height = 28

# 4. LOOP THROUGH AND APPLY STYLES
for col_idx, col in enumerate(ws.columns, start=1):
    for row_idx, cell in enumerate(col, start=1):
        cell.border = border_cell
        
        # Format the top Header row
        if row_idx == 1:
            cell.font = font_header
            cell.fill = fill_header
            cell.alignment = align_center
        # Format the Data rows
        else:
            cell.font = font_body
            ws.row_dimensions[row_idx].height = 20
            
            # Align categories and regions in the center for scannability
            if col_idx in [2, 5]: 
                cell.alignment = align_center
            else:
                cell.alignment = align_left
                
            # Apply modern zebra striping on alternate rows
            if row_idx % 2 == 0:
                cell.fill = fill_zebra

# 5. DYNAMIC COLUMN WIDTH AUTO-FITTER
# Prevents strings from wrapping awkwardly or being clipped off
for col in ws.columns:
    max_len = max(len(str(cell.value or '')) for cell in col)
    col_letter = col[0].column_letter
    ws.column_dimensions[col_letter].width = max(max_len + 4, 12)

# Save the polished workbook directly to disk
output_filename = "German_Medical_Leads_Sample.xlsx"
wb.save(output_filename)
print(f"🎉 Success! High-end professional sample saved as: {output_filename}")