# sauce-demo-automation

SauceDemo UI Automation Framework
Overview
This repository contains a robust End-to-End (E2E) UI Automation Framework for the SauceDemo e-commerce platform. The project is designed to demonstrate industry-standard automation practices, focusing on maintainability, scalability, and clean code.
Key Features
 * Design Pattern: Implemented Page Object Model (POM) to separate page-specific locators and behaviors from the actual test logic.
 * Language & Tools: Built using Python and Selenium WebDriver.
 * Validation: Comprehensive assertions for critical user flows including Login, Product Catalog, Cart Management, and Checkout.
 * Reporting: Clear console logging and status reporting for test execution.
Project Structure
├── pages/               # Page Objects (Locators and Page Actions)
│   ├── login_page.py
│   ├── inventory_page.py
│   └── cart_page.py
├── tests/               # Test Cases and Test Suites
│   ├── test_login.py
│   └── test_checkout_flow.py
├── utils/               # Reusable utility functions and WebDriver configurations
├── requirements.txt     # Project dependencies
└── README.md            # Project documentation

Tech Stack
 * Language: Python 3.x
 * Automation: Selenium WebDriver
 * Test Runner: Pytest (or Unittest)
 * Version Control: Git
Getting Started
Prerequisites
 * Python 3.x installed
 * Chrome Browser and ChromeDriver
Installation
 * Clone the repository:
   git clone https://github.com/Gterliuc3/sauce-demo-automation.git

 * Navigate to the project folder:
   cd sauce-demo-automation

 * Install dependencies:
   pip install -r requirements.txt

Running Tests
To execute the full test suite, run:
pytest tests/

Future Enhancements
 * [ ] Integration with GitHub Actions for CI/CD pipeline execution.
 * [ ] Implementation of Allure Reports for advanced visual reporting.
 * [ ] Cross-browser testing (Firefox, Safari) using remote drivers.
