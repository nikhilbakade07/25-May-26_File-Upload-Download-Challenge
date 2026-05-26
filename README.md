# 1. Initialize environment setup and dependencies
pip install -r requirements.txt
playwright install

# 2. Run your whole target test execution tree concurrently
pytest -n auto --html=report.html

# 3. View Allure Reports (If Allure Command-Line tools are installed locally)
allure serve allure-results