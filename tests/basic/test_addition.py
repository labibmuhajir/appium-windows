import allure

@allure.feature("Calculator")
@allure.story("Simple Addition Operation")
@allure.title("Test adding 5 + 6 equals 11")
@allure.severity(allure.severity_level.CRITICAL)
def test_addition(calculatorPage):

    with allure.step("Click number 5"):
        calculatorPage.btn_five.click()

    with allure.step("Click plus (+) button"):
        calculatorPage.btn_plus_sign.click()

    with allure.step("Click number 6"):
        calculatorPage.btn_six.click()

    with allure.step("Click equals (=) button"):
        calculatorPage.btn_equals_sign.click()

    with allure.step("Get the result from calculator display"):
        actual_text = calculatorPage.get_result()

    expected = "11"
    with allure.step(f"Verify that result is {expected}"):
        assert actual_text == expected, f"Error: Expected '{expected}', but got '{actual_text}'"