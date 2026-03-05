# Selenium Pytest Automation Framework

This project demonstrates a scalable Selenium automation framework built using Python and Pytest.

## Features

- Selenium WebDriver automation
- Pytest test framework
- Page Object Model (POM)
- Cross-browser testing
- Parallel execution
- Data-driven testing (JSON)
- Logging and screenshots
- HTML test reports

## Project Structure

config/ - configuration settings  
pages/ - page object classes  
tests/ - test scripts  
utils/ - utility modules  
test_data/ - external test data  
reports/ - generated test reports

## Run Tests

Run tests in Chrome:

pytest -v --browser=chrome

Run smoke tests:

pytest -v -m smoke
selenium-pytest-automation-framework
│
├── config        # Configuration files
├── pages         # Page Object Model classes
├── tests         # Test cases
├── utils         # Utilities (driver, logger, waits)
├── test_data     # JSON test data
├── reports       # HTML reports
├── conftest.py   # Pytest fixtures
├── pytest.ini    # Pytest configuration
├── requirements.txt
└── README.md
Run parallel tests:

pytest -n 2
