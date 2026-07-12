from selenium import webdriver
from selenium.webdriver.common.by import By


def test_form_submission():
    driver = webdriver.Chrome()

    driver.get("https://httpbin.org/forms/post")

    name = driver.find_element(By.NAME, "custname")
    name.send_keys("Илья Лавров")

    submit_button = driver.find_element(
        By.XPATH,
        "//button[contains(text(), 'Submit')]"
    )
    submit_button.click()

    assert driver.current_url != "https://httpbin.org/forms/post"

    driver.quit()
