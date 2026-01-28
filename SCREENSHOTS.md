# Screenshots Guide

For a professional GitHub repository, include the following screenshots to showcase your project visually.

## Recommended Screenshots

### 1. Summary Dashboard
**File:** `screenshots/01_summary_dashboard.png`

**What to capture:**
- The "Summary Dashboard" sheet from variance_analysis.xlsx
- Key Performance Indicators table
- Margin Analysis section
- Shows professional formatting with color coding

**Why it's important:**
- First thing visitors see
- Demonstrates executive-level reporting
- Shows the business value at a glance

### 2. Revenue Analysis Detail
**File:** `screenshots/02_revenue_analysis.png`

**What to capture:**
- The "Revenue Analysis" sheet
- Multiple product categories with variances
- Color-coded variance cells (green/red)
- Percentage calculations

**Why it's important:**
- Shows detailed analytical capability
- Demonstrates Excel automation skills
- Highlights formatting sophistication

### 3. Cost Analysis View
**File:** `screenshots/03_cost_analysis.png`

**What to capture:**
- The "Cost Analysis" sheet
- COGS and Operating Expense breakdown
- Quarterly trends
- Variance highlighting

**Why it's important:**
- Shows comprehensive cost tracking
- Demonstrates attention to detail
- Relevant for FP&A roles

### 4. Action Items Report
**File:** `screenshots/04_action_items.png`

**What to capture:**
- The "Action Items" sheet
- Priority levels (HIGH, MEDIUM)
- Issue descriptions
- Recommended actions

**Why it's important:**
- Shows decision-support capability
- Demonstrates business acumen
- Most valuable for corporate finance roles

### 5. Source Data Example
**File:** `screenshots/05_source_data.png`

**What to capture:**
- The "Budget" sheet from budget_data.xlsx
- Shows clean, professional data structure
- Formatted headers and numbers

**Why it's important:**
- Shows data handling skills
- Demonstrates attention to data quality
- Helps users understand input format

## How to Create Screenshots

### Option 1: Excel Screenshots (Recommended)

1. Open `output/variance_analysis.xlsx` in Excel
2. Navigate to each sheet mentioned above
3. Adjust zoom to fit key content (~80-100%)
4. Use Windows Snipping Tool or Mac Screenshot (Cmd+Shift+4)
5. Save with descriptive filenames

### Option 2: Python Automation

```python
# Use openpyxl and PIL to programmatically capture Excel ranges
# This is more advanced but ensures consistency
```

### Option 3: Google Sheets

1. Upload Excel file to Google Sheets
2. Use File > Download > PDF
3. Convert PDF pages to images
4. Crop and optimize

## Screenshot Specifications

**Dimensions:**
- Width: 1200-1600px (readable on GitHub)
- Height: Variable (capture full content)
- Format: PNG (best quality for text)

**Quality Guidelines:**
- High resolution (readable text)
- No personal or sensitive data
- Clean, professional appearance
- Consistent zoom level across shots

## Adding Screenshots to README

Once you have screenshots, update README.md:

```markdown
## 📸 Sample Output

### Executive Dashboard
![Summary Dashboard](screenshots/01_summary_dashboard.png)

### Revenue Variance Analysis
![Revenue Analysis](screenshots/02_revenue_analysis.png)

### Cost Breakdown
![Cost Analysis](screenshots/03_cost_analysis.png)

### Actionable Insights
![Action Items](screenshots/04_action_items.png)
```

## Alternative: Animated GIF

Create a quick demo showing:
1. Running the script
2. Opening the Excel file
3. Navigating through sheets

**Tools:**
- LICEcap (Windows/Mac)
- ScreenToGif (Windows)
- Kap (Mac)

**Specs:**
- Duration: 10-20 seconds
- File size: <5MB
- FPS: 10-15 (smooth but small file)

## README Banner Suggestion

Create a professional banner image:

**Content:**
- Project name: "Budget & Variance Analysis"
- Tagline: "Automated Financial Performance Tracking"
- Key icons: 📊 💰 📈

**Tools:**
- Canva (easiest)
- Figma (more control)
- Photoshop (professional)

**Dimensions:** 1200x400px

## Pro Tips

1. **Use Consistent Styling**: All screenshots should have same Excel theme
2. **Highlight Key Areas**: Use arrows or boxes to draw attention
3. **Context Matters**: Include enough content to understand the feature
4. **Mobile-Friendly**: Ensure screenshots are readable on small screens
5. **Update Regularly**: Refresh screenshots when UI changes

## Screenshot Checklist

Before publishing:
- [ ] All screenshots are high quality and readable
- [ ] No sensitive or personal data visible
- [ ] Files are reasonably sized (<500KB each)
- [ ] Filenames are descriptive and numbered
- [ ] Screenshots referenced in README.md
- [ ] Screenshots folder added to repository
- [ ] Banner/logo created (optional but recommended)

## Example Repository Layouts

**Minimal (Good):**
```
screenshots/
├── dashboard.png
├── analysis.png
└── action_items.png
```

**Professional (Better):**
```
screenshots/
├── 01_summary_dashboard.png
├── 02_revenue_analysis.png
├── 03_cost_analysis.png
├── 04_action_items.png
├── 05_source_data.png
└── banner.png
```

**Comprehensive (Best):**
```
screenshots/
├── dashboards/
│   ├── summary_kpis.png
│   └── margin_analysis.png
├── analysis/
│   ├── revenue_detail.png
│   ├── cost_detail.png
│   └── quarterly_trends.png
├── reports/
│   ├── action_items.png
│   └── recommendations.png
├── demo.gif
└── banner.png
```

---

**Note:** Don't commit actual Excel files if they contain real company data. Use sample data or sanitized examples only.
