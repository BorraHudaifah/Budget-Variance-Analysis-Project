# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2026-01-27

### Initial Release

#### Added
- **Core Analysis Engine**
  - Automated budget vs actual variance calculation
  - Multi-dimensional variance analysis (absolute and percentage)
  - Favorable/unfavorable classification logic
  - Quarterly and annual aggregation

- **Excel Report Generation**
  - Summary Dashboard with KPIs
  - Revenue Analysis sheet with category breakdown
  - Cost Analysis sheet with COGS and OpEx detail
  - Action Items sheet with prioritized recommendations
  - Professional formatting with color coding
  - Conditional highlighting for significant variances

- **Data Generation**
  - Sample data generator for demo purposes
  - Realistic retail/FMCG company scenario
  - 4 quarters of budget and actual data
  - 5 revenue categories + 6 cost categories

- **Financial Metrics**
  - Total Revenue calculation
  - COGS and Gross Profit
  - Gross Margin percentage
  - EBITDA calculation
  - Operating Expenses breakdown
  - Margin analysis in basis points

- **Documentation**
  - Comprehensive README with setup instructions
  - Methodology document with calculation formulas
  - Sample insights and recommendations
  - Quick Start guide
  - Contributing guidelines
  - Screenshots guide

- **Project Infrastructure**
  - Python requirements file
  - .gitignore for clean repository
  - MIT License
  - Organized folder structure

#### Features Highlights
- ✅ Zero-configuration setup
- ✅ Sample data included
- ✅ Professional Excel output
- ✅ Decision-support insights
- ✅ Extensible architecture
- ✅ Well-documented codebase

#### Technical Stack
- Python 3.8+
- pandas 2.0.0+
- openpyxl 3.1.0+
- numpy 1.24.0+

---

## [Unreleased]

### Planned Features

#### High Priority
- [ ] Charts and visualizations (matplotlib/plotly)
- [ ] Waterfall chart for variance breakdown
- [ ] PDF export functionality
- [ ] Command-line arguments for custom file paths

#### Medium Priority
- [ ] Year-over-year comparison
- [ ] Rolling forecasts
- [ ] Trend analysis
- [ ] Seasonality adjustments
- [ ] Multiple scenarios support

#### Low Priority
- [ ] Web dashboard (Flask/Streamlit)
- [ ] Database integration (PostgreSQL/MySQL)
- [ ] API for programmatic access
- [ ] Multi-company consolidation
- [ ] Multi-currency support
- [ ] Email report automation

### Known Issues
- None reported

### Ideas Under Consideration
- Integration with accounting software APIs (QuickBooks, Xero)
- Real-time data refresh capabilities
- Machine learning for anomaly detection
- Automated commentary generation
- Mobile-friendly reporting
- Integration with BI tools (Tableau, Power BI)

---

## Version History

### Version Numbering Scheme

**MAJOR.MINOR.PATCH**

- **MAJOR**: Incompatible API changes or major feature overhauls
- **MINOR**: Backward-compatible functionality additions
- **PATCH**: Backward-compatible bug fixes

### Release Notes Format

Each release includes:
- **Added**: New features
- **Changed**: Changes to existing functionality
- **Deprecated**: Features planned for removal
- **Removed**: Features removed in this release
- **Fixed**: Bug fixes
- **Security**: Security vulnerability fixes

---

## Future Roadmap

### Q1 2026
- Version 1.1: Add visualization capabilities
- Version 1.2: Implement trend analysis

### Q2 2026
- Version 1.3: Database integration
- Version 1.4: Web dashboard MVP

### Q3 2026
- Version 2.0: Complete feature overhaul with real-time capabilities

---

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines on:
- How to report bugs
- How to suggest features
- How to submit pull requests

---

## Acknowledgments

This project was created as a portfolio demonstration for corporate finance and financial analysis roles.

**Special Thanks:**
- Open-source Python community
- pandas and openpyxl maintainers
- Finance professionals who provided feedback

---

**Maintainer:** [Your Name]  
**Repository:** [GitHub URL]  
**License:** MIT
