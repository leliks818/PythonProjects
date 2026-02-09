import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
import time

@pytest.mark.smoke
@pytest.mark.ui
def test_form_elements(browser, wait_5, base_url, user_name):
    # browser.get(base_url)  # уже в фикстуре

    text_input = wait_5.until(
        EC.visibility_of_element_located(
            (By.XPATH, "//input[@data-testid='username-field']")
        )
    )
    assert text_input.is_displayed()

    placeholder = text_input.get_attribute("placeholder")
    assert placeholder == user_name["placeholder"]

    text_input.clear()  # хорошая практика
    text_input.send_keys(user_name["user_name_1"])
    time.sleep(1)
    text_input.clear()
    text_input.send_keys(user_name["user_name_2"])
    time.sleep(1)
    assert text_input.get_attribute("value") == user_name["user_name_2"]

@pytest.mark.smoke
@pytest.mark.ui
def test_email_field(browser, wait_5, base_url, user_data):
    email_input = browser.find_element(
        By.XPATH, "//input[@type='email' and @required]"
    )
    email_input.clear()
    email_input.send_keys(user_data["email"])

    assert email_input.get_attribute("value") == user_data["email"]

@pytest.mark.smoke
@pytest.mark.ui
@pytest.mark.skip
def test_password_field(browser, wait_5, base_url, user_data):

    password_input = browser.find_element(
        By.XPATH, "//input[@type='password' and @minlength='8']"
    )
    password_input.clear()
    password_input.send_keys(user_data["password"])

    assert password_input.get_attribute("value") == user_data["password"]

@pytest.mark.smoke
@pytest.mark.ui
def test_country_dropdown(browser, wait_5, base_url):
    browser.get(base_url)

    country_btn = browser.find_element(
        By.XPATH, "//button[@data-testid='country-dropdown']"
    )
    country_btn.click()

    first_country = wait_5.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//div[@role='option'][1]")
        )
    )
    first_country_text = first_country.text
    first_country.click()

    selected_country_text = country_btn.text
    assert first_country_text in selected_country_text

@pytest.mark.smoke
@pytest.mark.ui
def test_terms_checkbox(browser, base_url):
    browser.get(base_url)

    checkbox = browser.find_element(
        By.XPATH,
        "//input[@type='checkbox' and @data-testid='terms-agreement']"
    )
    if not checkbox.is_selected():
        checkbox.click()

    assert checkbox.is_selected()

