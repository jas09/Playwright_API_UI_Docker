# Playwright API + UI Automation Framework

## Overview

This project is a Hybrid Automation Framework built using:

- Python
- Playwright
- Pytest
- Pytest-BDD
- Page Object Model (POM)
- API Testing
- UI Testing

The framework supports End-to-End business validation by combining API and UI automation in a single test flow.

---

## Project Use Case

The automation flow validates the complete Order Transaction Journey:

1. Create an Order using API
2. Login to Application using UI
3. Navigate to Orders Page
4. Verify Order created via API
5. Delete Order using UI
6. Validate successful deletion

This approach reduces execution time by creating test data through APIs and validating business functionality through UI.

---

## Tech Stack

| Technology | Purpose |
|------------|----------|
| Python | Programming Language |
| Playwright | UI Automation |
| Pytest | Test Runner |
| Pytest-BDD | BDD Framework |
| Requests | API Automation |
| HTML Report | Test Reporting |

---

## Project Structure

```
Playwright_API_UI
│
├── assets/
│
├── Data/
│
├── features/
│   └── orderTransaction.feature
│
├── PageObject/
│   └── LoginPage.py
│
├── Utils/
│   └── APIUtils.py
│
├── test-results/
│
├── conftest.py
│
├── pytest.ini
│
├── requirements.txt
│
├── test_framework_web_api.py
│
├── test_pytestBDDTest.py
│
└── report.html
```

---

## Framework Design

### API Layer

Responsible for:

- Creating orders
- Deleting orders
- Authentication
- Payload handling
- Response validation

Location:

```
Utils/APIUtils.py
```

---

### UI Layer

Implemented using:

- Playwright
- Page Object Model

Location:

```
PageObject/
```

Example:

```
LoginPage.py
```

Responsibilities:

- Login
- Navigation
- Order Verification
- Order Deletion

---

### BDD Layer

Feature Files contain business scenarios.

Location:

```
features/
```

Example:

```
orderTransaction.feature
```

Sample Flow:

```gherkin
Feature: Order Transaction

  Scenario Outline: Verify order created through API successfully and then deleted

    Given place the item order with <username> and <password>
    And the user is on landing page

    When I Login to portal with <username> and <password>
    And navigate to orders page

    Then all created orders should be verified successfully
    And orders are deleted successfully
```

---

## Installation

### Clone Repository

```bash
git clone <repository-url>
cd Playwright_API_UI
```

---

### Create Virtual Environment

```bash
python -m venv venv
```

Activate Environment

Windows:

```bash
venv\Scripts\activate
```

Mac/Linux:

```bash
source venv/bin/activate
```

---

### Install Dependencies

```bash
pip install -r requirements.txt
```

Install Browsers

```bash
playwright install
```

---

## Running Tests

### Execute All Tests

```bash
pytest
```

### Execute Specific Test

```bash
pytest test_pytest_bdd_orderTransaction_test.py -v
```

### Execute Feature Based Tests

```bash
pytest -k order
```

### Run with HTML Report

```bash
pytest --html=report.html --self-contained-html
```

---

## Reports

Generated reports include:

- Execution Status
- Pass Percentage
- Failed Scenarios
- Execution Time
- Detailed Logs

Example:

```
report.html
```

Open directly in a browser after execution.

---

## Test Workflow

```text
API Create Order
       |
       ↓
Launch Browser
       |
       ↓
Login Application
       |
       ↓
Navigate Orders Page
       |
       ↓
Verify Order
       |
       ↓
Delete Order
       |
       ↓
Validate Deletion
```

---

## Fixtures Used

Framework uses Pytest Fixtures for:

- Browser Initialization
- Shared Test Data
- API Session Management
- Cross-Step Data Sharing

Example:

```python
@pytest.fixture
def shared_data():
    return {}
```

---

## Benefits

✅ Faster execution using API-driven test data creation

✅ End-to-End business validation

✅ BDD readable test scenarios

✅ Reusable Page Objects

✅ Maintainable framework structure

✅ Easy CI/CD integration

✅ Supports Jenkins Pipeline execution

---

## Jenkins Integration

Framework can be executed through Jenkins Pipeline.

Typical Pipeline Flow:

1. Pull source code from Git
2. Install dependencies
3. Execute Pytest
4. Generate reports
5. Publish HTML reports
6. Send Email Notifications
7. Update Jira Tickets

---

## Future Enhancements

- Allure Reporting
- Parallel Execution
- Docker Support
- GitHub Actions Integration
- Slack Notifications
- Jira Integration
- Cross Browser Execution
- Environment Management

---

## Author

Azharulla Mohammed

Senior QA Automation Engineer

Technologies:

- Selenium
- Playwright
- Pytest
- API Testing
- Jenkins
- Jira
- Python