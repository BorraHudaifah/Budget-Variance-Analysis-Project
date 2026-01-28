import pandas as pd
import numpy as np
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from datetime import datetime
import os

np.random.seed(42)

def generate_budget_data():
    """Generate quarterly budget data for FreshMart Retail"""
    
    quarters = ['Q1 2024', 'Q2 2024', 'Q3 2024', 'Q4 2024']
    
    budget_data = {
        'Period': quarters,
        'Beverages': [850000, 880000, 920000, 1100000],
        'Snacks': [620000, 640000, 670000, 850000],
        'Personal Care': [480000, 490000, 510000, 620000],
        'Household': [390000, 400000, 415000, 510000],
        'Fresh Foods': [710000, 730000, 760000, 920000],
        'COGS': [1850000, 1910000, 1995000, 2450000],
        'Marketing': [180000, 185000, 195000, 245000],
        'Staff Costs': [420000, 430000, 445000, 520000],
        'Rent & Utilities': [110000, 112000, 115000, 120000],
        'Logistics': [95000, 98000, 102000, 130000],
        'IT & Admin': [65000, 67000, 70000, 85000],
    }
    
    return pd.DataFrame(budget_data)

def generate_actual_data():
    """Generate actual performance data with realistic variances"""
    
    quarters = ['Q1 2024', 'Q2 2024', 'Q3 2024', 'Q4 2024']
    
    actual_data = {
        'Period': quarters,
        'Beverages': [835000, 905000, 895000, 1150000],
        'Snacks': [645000, 655000, 692000, 890000],
        'Personal Care': [465000, 510000, 498000, 635000],
        'Household': [402000, 395000, 428000, 495000],
        'Fresh Foods': [730000, 748000, 735000, 945000],
        'COGS': [1920000, 1985000, 2080000, 2580000],
        'Marketing': [195000, 192000, 208000, 255000],
        'Staff Costs': [435000, 445000, 460000, 548000],
        'Rent & Utilities': [110000, 115000, 118000, 122000],
        'Logistics': [102000, 105000, 110000, 145000],
        'IT & Admin': [68000, 70000, 75000, 92000],
    }
    
    return pd.DataFrame(actual_data)

def create_excel_file():
    """Create formatted Excel file with budget and actual data"""
    
    budget_df = generate_budget_data()
    actual_df = generate_actual_data()
    
    wb = Workbook()
    
    # Budget Sheet
    ws_budget = wb.active
    ws_budget.title = "Budget"
    
    # Headers
    header_fill = PatternFill(start_color='4472C4', end_color='4472C4', fill_type='solid')
    header_font = Font(bold=True, color='FFFFFF', size=11)
    
    headers = list(budget_df.columns)
    for col_idx, header in enumerate(headers, 1):
        cell = ws_budget.cell(row=1, column=col_idx, value=header)
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal='center', vertical='center')
    
    # Data
    for r_idx, row in enumerate(budget_df.values, 2):
        for c_idx, value in enumerate(row, 1):
            cell = ws_budget.cell(row=r_idx, column=c_idx, value=value)
            if c_idx > 1:
                cell.number_format = '$#,##0'
            cell.alignment = Alignment(horizontal='right' if c_idx > 1 else 'left')
    
    # Adjust column widths
    ws_budget.column_dimensions['A'].width = 12
    for col in range(2, len(headers) + 1):
        ws_budget.column_dimensions[chr(64 + col)].width = 14
    
    # Actual Sheet
    ws_actual = wb.create_sheet("Actual")
    
    for col_idx, header in enumerate(headers, 1):
        cell = ws_actual.cell(row=1, column=col_idx, value=header)
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal='center', vertical='center')
    
    for r_idx, row in enumerate(actual_df.values, 2):
        for c_idx, value in enumerate(row, 1):
            cell = ws_actual.cell(row=r_idx, column=c_idx, value=value)
            if c_idx > 1:
                cell.number_format = '$#,##0'
            cell.alignment = Alignment(horizontal='right' if c_idx > 1 else 'left')
    
    ws_actual.column_dimensions['A'].width = 12
    for col in range(2, len(headers) + 1):
        ws_actual.column_dimensions[chr(64 + col)].width = 14
    
    # Save file
    output_dir = 'data'
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, 'budget_data.xlsx')
    wb.save(output_path)
    
    print(f"Sample data generated successfully: {output_path}")
    print(f"\nBudget Summary:")
    print(f"  Periods: {len(budget_df)}")
    print(f"  Revenue Categories: 5")
    print(f"  Total Budget Revenue (Annual): ${budget_df.iloc[:, 1:6].sum().sum():,.0f}")
    print(f"\nActual Summary:")
    print(f"  Total Actual Revenue (Annual): ${actual_df.iloc[:, 1:6].sum().sum():,.0f}")
    
    return output_path

if __name__ == "__main__":
    create_excel_file()
