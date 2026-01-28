# Quick Start Guide

Get up and running with Budget Variance Analysis in 5 minutes!

## Prerequisites Check

Before starting, ensure you have:
- ✅ Python 3.8 or higher installed
- ✅ pip package manager
- ✅ Basic familiarity with command line

Check your Python version:
```bash
python --version
```

## Installation (3 steps)

### Step 1: Clone the Repository

```bash
git clone https://github.com/yourusername/budget-variance-analysis.git
cd budget-variance-analysis
```

### Step 2: Install Dependencies

```bash
pip install -r scripts/requirements.txt
```

This installs:
- `pandas` - Data manipulation
- `openpyxl` - Excel file handling
- `numpy` - Numerical computations

### Step 3: Run the Analysis

```bash
# Generate sample data
python scripts/generate_data.py

# Run variance analysis
python scripts/variance_analysis.py
```

That's it! Your analysis is ready in `output/variance_analysis.xlsx`

## What You Get

After running the scripts, you'll have:

### Input File
📁 `data/budget_data.xlsx`
- Budget figures (planned)
- Actual results (what happened)

### Output File
📁 `output/variance_analysis.xlsx` with 4 sheets:

1. **Summary Dashboard** 
   - High-level KPIs
   - Overall performance vs budget
   - Margin analysis

2. **Revenue Analysis**
   - Category-by-category breakdown
   - Quarterly trends
   - Variance highlighting

3. **Cost Analysis**
   - COGS and OpEx details
   - Cost overrun identification
   - Period comparisons

4. **Action Items**
   - Prioritized recommendations
   - Significant variances flagged
   - Suggested corrective actions

## Quick Customization

### Use Your Own Data

1. Open `data/budget_data.xlsx`
2. Replace with your data (keep the same structure)
3. Run: `python scripts/variance_analysis.py`

Your data should have:
- **Sheet 1: Budget** - Your planned figures
- **Sheet 2: Actual** - Your actual results
- **Columns**: Period, Revenue categories, COGS, Expenses

### Modify Analysis Parameters

Edit `scripts/variance_analysis.py`:

```python
# Change variance thresholds
SIGNIFICANT_VARIANCE_PCT = 5  # Default: 5%
HIGH_PRIORITY_VARIANCE_PCT = 10  # Default: 10%

# Change color scheme
FAVORABLE_COLOR = 'C6EFCE'  # Green
UNFAVORABLE_COLOR = 'FFC7CE'  # Red
```

## Understanding the Output

### Color Coding

- 🟢 **Green cells**: Favorable variance (good news!)
- 🔴 **Red cells**: Unfavorable variance (needs attention)
- 🟡 **Yellow cells**: Key assumptions or warnings

### Reading Variances

**Revenue Variances:**
- Positive = Actual > Budget = Good ✅
- Negative = Actual < Budget = Bad ❌

**Cost Variances:**
- Positive = Over budget = Bad ❌
- Negative = Under budget = Good ✅

### Priority Levels

- **HIGH**: Variance >10% or >$100k - immediate action needed
- **MEDIUM**: Variance 5-10% - review required
- **LOW**: Variance <5% - monitor only

## Common Issues & Solutions

### Issue: "ModuleNotFoundError: No module named 'pandas'"
**Solution:** Install dependencies
```bash
pip install -r scripts/requirements.txt
```

### Issue: "FileNotFoundError: data/budget_data.xlsx"
**Solution:** Generate sample data first
```bash
python scripts/generate_data.py
```

### Issue: Excel file won't open
**Solution:** Ensure you have Excel, LibreOffice, or Google Sheets installed

### Issue: Script runs but no output visible
**Solution:** Check the `output/` folder - file is there!

## Next Steps

Now that you have the basics working:

1. 📖 **Learn More**: Read [methodology.md](docs/methodology.md) to understand the calculations
2. 📊 **Review Insights**: Check [insights.md](docs/insights.md) for sample analysis
3. 🔧 **Customize**: Modify scripts for your specific needs
4. 🚀 **Share**: Use this in your portfolio or interviews!

## Example Use Cases

### For Job Interviews
"I built an automated variance analysis system that identifies cost overruns and generates actionable insights for management..."

### For Current Role
- Track departmental budgets monthly
- Identify cost-saving opportunities
- Support management decision-making

### For Learning
- Understand FP&A workflows
- Practice financial analysis
- Learn Python for finance

## Getting Help

Need assistance?

- 📖 Check the [README.md](README.md) for detailed documentation
- 🐛 Found a bug? Open an [Issue](../../issues)
- 💡 Have ideas? Start a [Discussion](../../discussions)
- 🤝 Want to contribute? See [CONTRIBUTING.md](CONTRIBUTING.md)

## Tips for Success

1. **Start Simple**: Use sample data first to understand the workflow
2. **Validate Results**: Cross-check a few calculations manually
3. **Iterate**: Start with basic analysis, add complexity gradually
4. **Document**: Keep notes on your customizations
5. **Version Control**: Use git to track changes

## Advanced Usage

Once comfortable with basics:

```bash
# Run with custom input/output paths
python scripts/variance_analysis.py \
    --input custom/my_data.xlsx \
    --output custom/my_report.xlsx

# Generate larger sample datasets
python scripts/generate_data.py --quarters 12

# Batch processing
for file in data/*.xlsx; do
    python scripts/variance_analysis.py --input "$file"
done
```

---

**Time to Complete:** ~5 minutes  
**Difficulty:** Beginner-friendly  
**Prerequisites:** Python basics

Happy analyzing! 📊✨
