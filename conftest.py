import pytest
import subprocess
import pytest

from appium import webdriver
from appium.options.common import AppiumOptions

from pages.calculator_page import CalculatorPage


@pytest.fixture(scope="function")
def driver():
    appiumUrl = 'http://127.0.0.1:4723'
    caps = {
        "platformName": "Windows",
        "appium:automationName": "windows",
        "appium:deviceName": "WindowsPC",
        "appium:app": "Microsoft.WindowsCalculator_8wekyb3d8bbwe!App",
        "appium:appWorkingDir": "C:\\Program Files\\MyApp"
    }
    options = AppiumOptions()
    options.load_capabilities(caps)

    # Inisialisasi driver
    _driver = webdriver.Remote(appiumUrl, options=options)
    
    yield _driver  # Memberikan driver ke fungsi test
    
    _driver.quit() # Tutup aplikasi setelah test selesai

@pytest.fixture()
def calculatorPage(driver):
    return CalculatorPage(driver)


ALLURE_RESULTS = "reports/allure-results"
ALLURE_REPORT = "reports/allure-report"

def pytest_sessionfinish(session, exitstatus):
    subprocess.run(
        ["tools/allure/bin/allure.bat", "generate",
         ALLURE_RESULTS,
         "-o", ALLURE_REPORT,
         "--clean"],
        shell=True
    )

    subprocess.Popen(
        ["tools/allure/bin/allure.bat", "open",
         ALLURE_REPORT],
        shell=True
    )