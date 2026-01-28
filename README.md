# Budget & Variance Analysis Project

## 📊 Overview

A comprehensive budgeting and variance analysis project designed for corporate finance roles, featuring actual vs budget performance tracking for a retail/FMCG company. This project demonstrates financial decision-support capabilities through detailed variance analysis, highlighting cost overruns and margin impact.

## 🎯 Business Case

This project analyzes quarterly performance for **FreshMart Retail**, a mid-sized FMCG company, comparing actual results against budgeted figures across:
- Revenue streams (multiple product categories)
- Cost structures (COGS, Operating Expenses)
- Profitability metrics (Gross Margin, EBITDA, Net Income)
- Key performance indicators

## 📁 Project Structure

```
budget-variance-analysis/
│
├── data/
│   └── budget_data.xlsx           # Source data with Budget and Actuals
│
├── output/
│   └── variance_analysis.xlsx     # Complete variance analysis report
│
├── scripts/
│   ├── generate_data.py           # Generate sample budget/actual data
│   ├── variance_analysis.py       # Core analysis engine
│   └── requirements.txt           # Python dependencies
│
├── docs/
│   ├── methodology.md             # Analysis methodology
│   └── insights.md                # Key findings and recommendations
│
└── README.md                      # This file
```

## 🚀 Features

### 1. **Multi-dimensional Variance Analysis**
- Absolute variance (Actual - Budget)
- Percentage variance ((Actual - Budget) / Budget)
- Favorable/Unfavorable classification

### 2. **Comprehensive Financial Metrics**
- Revenue by product category
- Cost of Goods Sold (COGS)
- Gross Profit & Margin %
- Operating Expenses breakdown
- EBITDA & Net Income
- Key financial ratios

### 3. **Visual Dashboard Elements**
- Conditional formatting for quick insights
- Variance flags (favorable/unfavorable)
- YTD and quarterly analysis
- Waterfall effect tracking

### 4. **Decision-Support Insights**
- Cost overrun identification
- Margin impact analysis
- Action item recommendations
- Root cause analysis framework

## 🛠️ Installation & Setup

### Prerequisites
- Python 3.8+
- pip package manager

### Installation Steps

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/budget-variance-analysis.git
cd budget-variance-analysis
```

2. **Install dependencies**
```bash
pip install -r scripts/requirements.txt
```

3. **Generate sample data (optional)**
```bash
python scripts/generate_data.py
```

4. **Run variance analysis**
```bash
python scripts/variance_analysis.py
```

## 📈 Usage

### Option 1: Use Pre-generated Data
The repository includes sample data in `data/budget_data.xlsx` that you can use directly.

### Option 2: Generate New Data
Run the data generator to create fresh sample data:
```bash
python scripts/generate_data.py
```

### Option 3: Use Your Own Data
Replace `data/budget_data.xlsx` with your own data following the same structure:
- Sheet 1: Budget data
- Sheet 2: Actual data
- Required columns: Period, Revenue categories, COGS, Operating expenses

## 📊 Output Files

The analysis generates `output/variance_analysis.xlsx` with multiple sheets:

1. **Summary Dashboard** - High-level KPIs and variance overview
2. **Revenue Analysis** - Detailed revenue variance by category
3. **Cost Analysis** - COGS and OpEx variance breakdown
4. **Margin Analysis** - Profitability metrics and margin impact
5. **Quarterly Trends** - Period-over-period comparison
6. **Action Items** - Recommended actions for significant variances

## 🎓 Key Concepts Demonstrated

### Financial Analysis Skills
- Budget vs Actual variance calculation
- Financial modeling best practices
- Multi-period analysis
- KPI tracking and reporting

### Technical Skills
- Python (pandas, openpyxl)
- Excel automation
- Data visualization
- Conditional formatting

### Business Skills
- Decision-support analysis
- Executive reporting
- Root cause identification
- Actionable recommendations

## 📋 Sample Insights

The analysis typically reveals:

- **Revenue Variances**: Product categories performing above/below budget
- **Cost Overruns**: Areas where costs exceeded planned levels
- **Margin Compression**: Impact of cost increases on profitability
- **Operational Efficiency**: OpEx trends vs revenue performance

## 🔧 Customization

### Modify Analysis Parameters
Edit `scripts/variance_analysis.py` to adjust:
- Variance thresholds for flagging
- Color coding schemes
- Additional calculated metrics
- Report formatting

### Add New Categories
Update the data structure in `generate_data.py` to include:
- Additional revenue streams
- New expense categories
- Different time periods
- Regional breakdowns

## 📚 Documentation

- **[Methodology](docs/methodology.md)**: Detailed explanation of analysis approach
- **[Insights](docs/insights.md)**: Sample findings and recommendations

## 🎯 Use Cases

This project is ideal for:
- **Finance Professionals**: Portfolio demonstration for FP&A roles
- **Business Analysts**: Showcasing analytical capabilities
- **Students**: Learning financial variance analysis
- **Managers**: Template for departmental budget tracking

## 🤝 Contributing

Contributions are welcome! Areas for enhancement:
- Additional visualization options
- Integration with BI tools
- Multi-currency support
- Forecasting modules

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 👤 Author

Created as a portfolio project demonstrating corporate finance and financial analysis capabilities.

## 🔗 Related Projects

- Financial Modeling Templates
- Dashboard Automation Tools
- Performance Analytics Frameworks

## 📞 Contact

For questions or feedback about this project, please open an issue on GitHub.

---

**Note**: This project uses synthetic data for demonstration purposes. All financial figures and company names are fictional.
