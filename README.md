
# ShopEase QA Automation Framework

![API Regression Tests](https://github.com/Nalini8816/ShopEase_QA_Automation/actions/workflows/api-regression.yml/badge.svg)

A Python-based QA automation portfolio project demonstrating API testing, UI automation, reusable framework design, and CI/CD integration using Jenkins.


## Project Overview

ShopEase QA Automation is an automation testing framework developed to validate e-commerce application workflows.

The framework is designed to support:
- API automation testing
- UI automation using Playwright and Selenium
- Reusable test utilities and configuration
- Regression test execution using PyTest
- Automated test reporting using Allure
- CI/CD integration using Jenkins

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Test Framework | PyTest |
| UI Automation | Playwright, Selenium WebDriver |
| API Automation | Requests |
| API Validation | JSON Schema |
| Configuration | YAML, Properties |
| Reporting | Allure, PyTest HTML |
| CI/CD | Jenkins, GitHub Actions |
| Version Control | Git, GitHub |
| IDE | Visual Studio Code |

## Framework Structure

```text
ShopEase_QA_Automation/
│
├── api/
│   ├── clients/
│   ├── endpoints/
│   └── schemas/
│
├── config/
├── core/
├── pages/
│   ├── playwright/
│   └── selenium/
│
├── tests/
│   ├── api/
│   ├── playwright/
│   └── selenium/
│
├── test_data/
├── utilities/
├── reports/
├── logs/
├── screenshots/
│
├── conftest.py
├── pytest.ini
├── requirements.txt
├── Jenkinsfile
└── README.md
```

## API Automation Coverage

The current API regression suite contains 54 automated tests across 11 test modules.

Coverage includes:

- User API testing
- Authentication testing
- Product API testing
- Cart endpoint testing
- Order API testing
- Address validation
- Review-related validation
- Cart and wishlist integration logic
- Wishlist business logic
- API fixture validation
- JSON Schema validation

**API Test Execution Result**

| Metric | Result |
|---|---:|
| Total Tests | 54 |
| Passed | 54 |
| Failed | 0 |
| Pass Rate | 100% |

These results are from Jenkins Build #14, executed on December 29, 2026.

Note: Some cart and wishlist functionality is implemented as local Python business logic. Address and review validation use data available through the API rather than separate standalone backend resources.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Nalini8816/ShopEase_QA_Automation.git
```

### 2. Navigate to the project

```bash
cd ShopEase_QA_Automation
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Running API Tests

Run all API tests:

```bash
python -m pytest tests/api -v -s
```

Run API regression tests:

```bash
python -m pytest tests/api -m regression -v -s
```

Generate an Allure results directory:

```bash
python -m pytest tests/api -m regression -v --alluredir=reports/allure-results
```

## Allure Reporting

Allure is integrated with PyTest to generate detailed test execution reports.

The report provides:
- Total test execution count
- Passed and failed test results
- Test suite organization
- Execution metadata
- Test-level details

## Jenkins CI/CD Integration

The project includes a `Jenkinsfile` to automate API regression execution.

Pipeline stages:

1. Checkout source code from GitHub.
2. Set up the Python virtual environment.
3. Install Python dependencies.
4. Execute API regression tests.
5. Generate JUnit test results.
6. Generate and publish the Allure report.

**Verified CI/CD result:** Jenkins Build #14 completed successfully with 54 passed tests and no failures.

## Repository

GitHub Repository:

https://github.com/Nalini8816/ShopEase_QA_Automation

## Project Purpose

This project is a QA automation portfolio project created for practical learning and demonstration of automation testing concepts, framework development, API validation, and CI/CD integration.
