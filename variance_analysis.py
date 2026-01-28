import pandas as pd
import numpy as np
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side, numbers
from openpyxl.utils import get_column_letter
import os

def load_data(file_path):
    """Load budget and actual data from Excel"""
    budget_df = pd.read_excel(file_path, sheet_name='Budget')
    actual_df = pd.read_excel(file_path, sheet_name='Actual')
    return budget_df, actual_df

def calculate_variances(budget_df, actual_df):
    """Calculate variance metrics"""
    
    variance_df = budget_df.copy()
    variance_df.iloc[:, 0] = budget_df.iloc[:, 0]
    
    for col in budget_df.columns[1:]:
        budget_col = f"{col}_Budget"
        actual_col = f"{col}_Actual"
        variance_col = f"{col}_Variance"
        variance_pct_col = f"{col}_Variance_%"
        
        variance_df[budget_col] = budget_df[col]
        variance_df[actual_col] = actual_df[col]
        variance_df[variance_col] = actual_df[col] - budget_df[col]
        variance_df[variance_pct_col] = np.where(
            budget_df[col] != 0,
            ((actual_df[col] - budget_df[col]) / budget_df[col]) * 100,
            0
        )
    
    variance_df = variance_df.drop(columns=budget_df.columns[1:])
    
    return variance_df

def create_summary_sheet(wb, budget_df, actual_df):
    """Create executive summary dashboard"""
    ws = wb.create_sheet("Summary Dashboard", 0)
    
    # Title
    ws['A1'] = "FreshMart Retail - Budget Variance Analysis"
    ws['A1'].font = Font(size=16, bold=True, color='1F4E78')
    ws.merge_cells('A1:F1')
    ws['A1'].alignment = Alignment(horizontal='center')
    
    ws['A2'] = f"Analysis Date: {pd.Timestamp.now().strftime('%B %d, %Y')}"
    ws['A2'].font = Font(size=10, italic=True)
    ws.merge_cells('A2:F2')
    ws['A2'].alignment = Alignment(horizontal='center')
    
    # Revenue columns
    revenue_cols = ['Beverages', 'Snacks', 'Personal Care', 'Household', 'Fresh Foods']
    
    # Calculate totals
    total_budget_revenue = budget_df[revenue_cols].sum().sum()
    total_actual_revenue = actual_df[revenue_cols].sum().sum()
    revenue_variance = total_actual_revenue - total_budget_revenue
    revenue_variance_pct = (revenue_variance / total_budget_revenue) * 100
    
    total_budget_cogs = budget_df['COGS'].sum()
    total_actual_cogs = actual_df['COGS'].sum()
    cogs_variance = total_actual_cogs - total_budget_cogs
    
    budget_gross_profit = total_budget_revenue - total_budget_cogs
    actual_gross_profit = total_actual_revenue - total_actual_cogs
    gp_margin_budget = (budget_gross_profit / total_budget_revenue) * 100
    gp_margin_actual = (actual_gross_profit / total_actual_revenue) * 100
    
    opex_cols = ['Marketing', 'Staff Costs', 'Rent & Utilities', 'Logistics', 'IT & Admin']
    total_budget_opex = budget_df[opex_cols].sum().sum()
    total_actual_opex = actual_df[opex_cols].sum().sum()
    opex_variance = total_actual_opex - total_budget_opex
    
    budget_ebitda = budget_gross_profit - total_budget_opex
    actual_ebitda = actual_gross_profit - total_actual_opex
    ebitda_variance = actual_ebitda - budget_ebitda
    
    # KPI Section
    row = 4
    ws[f'A{row}'] = "KEY PERFORMANCE INDICATORS"
    ws[f'A{row}'].font = Font(size=12, bold=True, color='FFFFFF')
    ws[f'A{row}'].fill = PatternFill(start_color='4472C4', end_color='4472C4', fill_type='solid')
    ws.merge_cells(f'A{row}:F{row}')
    
    row += 1
    headers = ['Metric', 'Budget', 'Actual', 'Variance', 'Variance %', 'Status']
    for col_idx, header in enumerate(headers, 1):
        cell = ws.cell(row=row, column=col_idx, value=header)
        cell.font = Font(bold=True)
        cell.fill = PatternFill(start_color='D9E1F2', end_color='D9E1F2', fill_type='solid')
        cell.alignment = Alignment(horizontal='center')
    
    # KPI Data
    kpis = [
        ('Total Revenue', total_budget_revenue, total_actual_revenue, True),
        ('COGS', total_budget_cogs, total_actual_cogs, False),
        ('Gross Profit', budget_gross_profit, actual_gross_profit, True),
        ('Operating Expenses', total_budget_opex, total_actual_opex, False),
        ('EBITDA', budget_ebitda, actual_ebitda, True),
    ]
    
    row += 1
    for kpi_name, budget_val, actual_val, favorable_higher in kpis:
        variance = actual_val - budget_val
        variance_pct = (variance / budget_val) * 100 if budget_val != 0 else 0
        
        ws.cell(row=row, column=1, value=kpi_name).font = Font(bold=True)
        ws.cell(row=row, column=2, value=budget_val).number_format = '$#,##0'
        ws.cell(row=row, column=3, value=actual_val).number_format = '$#,##0'
        ws.cell(row=row, column=4, value=variance).number_format = '$#,##0;($#,##0);-'
        ws.cell(row=row, column=5, value=variance_pct / 100).number_format = '0.0%'
        
        # Status
        is_favorable = (variance > 0 and favorable_higher) or (variance < 0 and not favorable_higher)
        status = "✓ Favorable" if is_favorable else "✗ Unfavorable"
        status_cell = ws.cell(row=row, column=6, value=status)
        status_cell.font = Font(color='006100' if is_favorable else 'C00000')
        status_cell.alignment = Alignment(horizontal='center')
        
        row += 1
    
    # Margin Analysis
    row += 1
    ws[f'A{row}'] = "MARGIN ANALYSIS"
    ws[f'A{row}'].font = Font(size=12, bold=True, color='FFFFFF')
    ws[f'A{row}'].fill = PatternFill(start_color='70AD47', end_color='70AD47', fill_type='solid')
    ws.merge_cells(f'A{row}:D{row}')
    
    row += 1
    for col_idx, header in enumerate(['Metric', 'Budget', 'Actual', 'Variance (bps)'], 1):
        cell = ws.cell(row=row, column=col_idx, value=header)
        cell.font = Font(bold=True)
        cell.fill = PatternFill(start_color='E2EFDA', end_color='E2EFDA', fill_type='solid')
        cell.alignment = Alignment(horizontal='center')
    
    row += 1
    margin_variance_bps = (gp_margin_actual - gp_margin_budget) * 100
    ws.cell(row=row, column=1, value="Gross Profit Margin").font = Font(bold=True)
    ws.cell(row=row, column=2, value=gp_margin_budget / 100).number_format = '0.0%'
    ws.cell(row=row, column=3, value=gp_margin_actual / 100).number_format = '0.0%'
    ws.cell(row=row, column=4, value=margin_variance_bps).number_format = '0'
    
    # Column widths
    ws.column_dimensions['A'].width = 20
    ws.column_dimensions['B'].width = 14
    ws.column_dimensions['C'].width = 14
    ws.column_dimensions['D'].width = 14
    ws.column_dimensions['E'].width = 12
    ws.column_dimensions['F'].width = 14

def create_detailed_variance_sheet(wb, variance_df, sheet_name, columns_subset):
    """Create detailed variance analysis for specific categories"""
    ws = wb.create_sheet(sheet_name)
    
    # Write data starting from row 1
    current_row = 1
    
    # Headers
    headers = ['Period']
    for col in columns_subset:
        headers.extend([f'{col}_Budget', f'{col}_Actual', f'{col}_Variance', f'{col}_Variance_%'])
    
    header_fill = PatternFill(start_color='4472C4', end_color='4472C4', fill_type='solid')
    header_font = Font(bold=True, color='FFFFFF', size=10)
    
    for col_idx, header in enumerate(headers, 1):
        cell = ws.cell(row=current_row, column=col_idx, value=header.replace('_', ' '))
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal='center', vertical='center', wrap_text=True)
    
    current_row += 1
    
    # Data rows
    for _, row in variance_df.iterrows():
        ws.cell(row=current_row, column=1, value=row['Period'])
        col_idx = 2
        
        for col in columns_subset:
            budget_val = row.get(f'{col}_Budget', 0)
            actual_val = row.get(f'{col}_Actual', 0)
            variance_val = row.get(f'{col}_Variance', 0)
            variance_pct = row.get(f'{col}_Variance_%', 0)
            
            ws.cell(row=current_row, column=col_idx, value=budget_val).number_format = '$#,##0'
            ws.cell(row=current_row, column=col_idx + 1, value=actual_val).number_format = '$#,##0'
            
            var_cell = ws.cell(row=current_row, column=col_idx + 2, value=variance_val)
            var_cell.number_format = '$#,##0;($#,##0);-'
            if variance_val != 0:
                var_cell.fill = PatternFill(start_color='C6EFCE' if variance_val > 0 else 'FFC7CE', 
                                           end_color='C6EFCE' if variance_val > 0 else 'FFC7CE', 
                                           fill_type='solid')
            
            var_pct_cell = ws.cell(row=current_row, column=col_idx + 3, value=variance_pct / 100)
            var_pct_cell.number_format = '0.0%'
            
            col_idx += 4
        
        current_row += 1
    
    # Column widths
    ws.column_dimensions['A'].width = 12
    for col in range(2, len(headers) + 1):
        ws.column_dimensions[get_column_letter(col)].width = 13

def create_action_items_sheet(wb, variance_df):
    """Create action items based on significant variances"""
    ws = wb.create_sheet("Action Items")
    
    ws['A1'] = "RECOMMENDED ACTIONS - Significant Variances"
    ws['A1'].font = Font(size=14, bold=True, color='C00000')
    ws.merge_cells('A1:E1')
    
    headers = ['Priority', 'Category', 'Issue', 'Variance', 'Recommended Action']
    row = 3
    for col_idx, header in enumerate(headers, 1):
        cell = ws.cell(row=row, column=col_idx, value=header)
        cell.font = Font(bold=True, color='FFFFFF')
        cell.fill = PatternFill(start_color='C00000', end_color='C00000', fill_type='solid')
        cell.alignment = Alignment(horizontal='center')
    
    row += 1
    
    # Analyze variances and create action items
    revenue_cols = ['Beverages', 'Snacks', 'Personal Care', 'Household', 'Fresh Foods']
    cost_cols = ['COGS', 'Marketing', 'Staff Costs', 'Logistics']
    
    actions = []
    
    for col in revenue_cols + cost_cols:
        total_variance = variance_df[f'{col}_Variance'].sum()
        avg_variance_pct = variance_df[f'{col}_Variance_%'].mean()
        
        if abs(avg_variance_pct) > 5:
            priority = 'HIGH' if abs(avg_variance_pct) > 10 else 'MEDIUM'
            
            if col in revenue_cols and total_variance < 0:
                issue = f"Revenue shortfall of ${abs(total_variance):,.0f}"
                action = f"Review pricing strategy, marketing effectiveness, and market conditions for {col}"
            elif col in revenue_cols and total_variance > 0:
                issue = f"Revenue overperformance of ${total_variance:,.0f}"
                action = f"Analyze success factors in {col} for replication across categories"
            elif col == 'COGS' and total_variance > 0:
                issue = f"Cost overrun of ${total_variance:,.0f}"
                action = "Negotiate supplier contracts, review wastage, optimize procurement"
            elif col in cost_cols and total_variance > 0:
                issue = f"Expense overrun of ${total_variance:,.0f}"
                action = f"Review {col} efficiency, identify cost-saving opportunities"
            else:
                continue
            
            actions.append((priority, col, issue, total_variance, action))
    
    # Sort by absolute variance
    actions.sort(key=lambda x: abs(x[3]), reverse=True)
    
    for priority, category, issue, variance, action in actions:
        ws.cell(row=row, column=1, value=priority).font = Font(bold=True, 
                                                                color='C00000' if priority == 'HIGH' else 'FF6600')
        ws.cell(row=row, column=2, value=category).font = Font(bold=True)
        ws.cell(row=row, column=3, value=issue)
        ws.cell(row=row, column=4, value=variance).number_format = '$#,##0;($#,##0)'
        ws.cell(row=row, column=5, value=action)
        
        for col_idx in range(1, 6):
            ws.cell(row=row, column=col_idx).alignment = Alignment(wrap_text=True, vertical='top')
        
        row += 1
    
    # Column widths
    ws.column_dimensions['A'].width = 10
    ws.column_dimensions['B'].width = 15
    ws.column_dimensions['C'].width = 25
    ws.column_dimensions['D'].width = 15
    ws.column_dimensions['E'].width = 50
    
    # Row heights
    for r in range(4, row):
        ws.row_dimensions[r].height = 40

def create_variance_analysis_report(input_file='data/budget_data.xlsx', 
                                   output_file='output/variance_analysis.xlsx'):
    """Main function to create complete variance analysis report"""
    
    print("Loading data...")
    budget_df, actual_df = load_data(input_file)
    
    print("Calculating variances...")
    variance_df = calculate_variances(budget_df, actual_df)
    
    print("Creating report...")
    wb = Workbook()
    wb.remove(wb.active)
    
    create_summary_sheet(wb, budget_df, actual_df)
    
    revenue_cols = ['Beverages', 'Snacks', 'Personal Care', 'Household', 'Fresh Foods']
    create_detailed_variance_sheet(wb, variance_df, "Revenue Analysis", revenue_cols)
    
    cost_cols = ['COGS', 'Marketing', 'Staff Costs', 'Rent & Utilities', 'Logistics', 'IT & Admin']
    create_detailed_variance_sheet(wb, variance_df, "Cost Analysis", cost_cols)
    
    create_action_items_sheet(wb, variance_df)
    
    os.makedirs(os.path.dirname(output_file), exist_ok=True)
    wb.save(output_file)
    
    print(f"\n✓ Variance analysis complete!")
    print(f"✓ Report saved to: {output_file}")
    print(f"\nReport includes:")
    print("  - Summary Dashboard with KPIs")
    print("  - Revenue Variance Analysis")
    print("  - Cost Variance Analysis")
    print("  - Action Items & Recommendations")
    
    return output_file

if __name__ == "__main__":
    create_variance_analysis_report()
