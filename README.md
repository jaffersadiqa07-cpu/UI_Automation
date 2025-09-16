# UI Automation Framework - Selenium Python

## Overview
This framework automates UI flows of [Practice Automation Testing](https://practice.automationtesting.in/) using Selenium WebDriver + Python + Pytest.

### Features
- Page Object Model (POM)
- Data-driven user generation with Faker
- Positive & negative test coverage
- HTML reporting

### Test Case Details
- Test cases are present under tests folder
- test_reg_login : Covers user registration and login verification.
- test_cart : Validates adding a product to the cart, checking its presence, and deleting it.
- test_address : Tests adding a billing address and verifies error handling when required details are missing.

## How to Run
1. Install dependencies
```bash
pip install -r requirements.txt
```
2. Run tests
```bash
pytest
```
3. Run Positive Test
```bash
pytest -m positive
```
4. Run Negative Test
```bash
pytest -m negative
```

3. Reports will be available under `reports/report.html`
"# UI_Automation" 
"# UI_Automation" 
"# UI_Automation" 
