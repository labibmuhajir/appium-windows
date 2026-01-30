import allure

@allure.feature("Calculator")
@allure.story("Simple Squared Operation")
@allure.title("Test squaring 5 to get 25")
@allure.severity(allure.severity_level.CRITICAL)
def test_simple_squared(calculatorPage):

    with allure.step("Click number 5"):
        calculatorPage.btn_five.click()

    with allure.step("Click squared button"):
        calculatorPage.btn_squared.click()

    with allure.step("Get the result"):
        actual = calculatorPage.get_result()

    expected = "25"

    with allure.step(f"Verify result is {expected}"):
        assert actual == expected, f"Error: Expected '{expected}', but got '{actual}'"