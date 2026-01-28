# Contributing to Budget Variance Analysis

Thank you for considering contributing to this project! This document provides guidelines for contributing.

## How to Contribute

### Reporting Issues

If you find a bug or have a suggestion for improvement:

1. Check if the issue already exists in the [Issues](../../issues) section
2. If not, create a new issue with:
   - Clear, descriptive title
   - Detailed description of the issue/suggestion
   - Steps to reproduce (for bugs)
   - Expected vs actual behavior
   - Your environment details (Python version, OS, etc.)

### Suggesting Enhancements

We welcome suggestions for new features or improvements:

- **Analysis Features**: New variance metrics, ratios, or KPIs
- **Visualization**: Charts, dashboards, or formatting improvements
- **Automation**: Data pipeline improvements or integration ideas
- **Documentation**: Clarifications, examples, or tutorials

### Code Contributions

#### Setting Up Development Environment

1. Fork the repository
2. Clone your fork:
   ```bash
   git clone https://github.com/your-username/budget-variance-analysis.git
   cd budget-variance-analysis
   ```
3. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
4. Install dependencies:
   ```bash
   pip install -r scripts/requirements.txt
   ```

#### Making Changes

1. Create a new branch:
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. Make your changes:
   - Follow PEP 8 style guidelines for Python code
   - Add comments for complex logic
   - Update documentation if needed

3. Test your changes:
   ```bash
   python scripts/generate_data.py
   python scripts/variance_analysis.py
   ```

4. Commit your changes:
   ```bash
   git add .
   git commit -m "Add: Brief description of your changes"
   ```

5. Push to your fork:
   ```bash
   git push origin feature/your-feature-name
   ```

6. Create a Pull Request:
   - Go to the original repository
   - Click "New Pull Request"
   - Select your branch
   - Provide a clear description of your changes

#### Pull Request Guidelines

- **Title**: Clear and descriptive
- **Description**: 
  - What changes were made
  - Why the changes were necessary
  - Any breaking changes
  - Screenshots (if applicable)
- **Testing**: Confirm all scripts run without errors
- **Documentation**: Update README.md if needed

### Code Style Guidelines

#### Python Code

- Follow PEP 8 conventions
- Use meaningful variable names
- Add docstrings for functions:
  ```python
  def calculate_variance(budget, actual):
      """
      Calculate variance between budget and actual values.
      
      Args:
          budget (float): Budgeted amount
          actual (float): Actual amount
          
      Returns:
          float: Variance (actual - budget)
      """
      return actual - budget
  ```

- Keep functions focused and modular
- Avoid hardcoding values; use constants or configuration

#### Excel Output

- Use consistent formatting
- Apply color coding standards (see methodology.md)
- Ensure formulas are clear and auditable
- Test with different data ranges

### Areas for Contribution

#### Priority Areas

1. **Enhanced Visualizations**
   - Charts using matplotlib/plotly
   - Integrated Excel charts
   - Waterfall charts for variance breakdown

2. **Additional Analysis**
   - Trend analysis and forecasting
   - Seasonality adjustments
   - Rolling averages and moving trends
   - Year-over-year comparisons

3. **Data Integration**
   - CSV import functionality
   - Database connectivity (SQL)
   - API integrations (accounting systems)
   - Multi-company consolidation

4. **Reporting Enhancements**
   - Executive summary generator
   - Automated email reports
   - PDF export functionality
   - PowerPoint slide generation

5. **Testing & Validation**
   - Unit tests for calculation functions
   - Data validation checks
   - Error handling improvements
   - Edge case testing

#### Nice-to-Have Features

- Multi-currency support
- Multi-language reports
- Interactive web dashboard
- Real-time data refresh
- Budget revision tracking
- Drill-down capabilities
- Benchmarking against industry

### Documentation Contributions

Documentation is as important as code! Contributions include:

- Improving README clarity
- Adding code examples
- Creating tutorials or guides
- Fixing typos or errors
- Translating documentation

### Questions?

If you have questions about contributing:

- Open a discussion in [Discussions](../../discussions)
- Review existing issues for similar questions
- Reach out via the contact information in the README

## Code of Conduct

### Our Pledge

We are committed to providing a welcoming and inclusive environment for all contributors, regardless of:

- Age
- Body size
- Disability
- Ethnicity
- Gender identity and expression
- Level of experience
- Nationality
- Personal appearance
- Race
- Religion
- Sexual identity and orientation

### Our Standards

**Positive behavior includes:**
- Using welcoming and inclusive language
- Being respectful of differing viewpoints
- Accepting constructive criticism gracefully
- Focusing on what's best for the community
- Showing empathy towards others

**Unacceptable behavior includes:**
- Trolling, insulting comments, or personal attacks
- Public or private harassment
- Publishing others' private information
- Other conduct inappropriate in a professional setting

### Enforcement

Instances of unacceptable behavior may be reported to the project maintainers. All complaints will be reviewed and investigated fairly.

## Recognition

Contributors will be recognized in the project:

- Added to CONTRIBUTORS.md (if you make significant contributions)
- Mentioned in release notes for feature additions
- Referenced in documentation for major improvements

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

---

Thank you for contributing to make this project better! 🎉
