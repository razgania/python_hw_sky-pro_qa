from selenium import webdriver
from selenium.webdriver.common.by import By


def test_navigation():
    driver = webdriver.Chrome()

    base_url = "https://httpbin.qa-territory.online/"

    # Открытие страницы
    driver.get(base_url)

    # Найти и кликнуть на ссылку
    driver.find_element(By.LINK_TEXT, "HTML Form").click()

    # Проверить, что URL изменился
    assert "/forms/post" in driver.current_url

    # Возвращение на главную страницу
    driver.back()

    assert driver.current_url == base_url
    driver.quit()
