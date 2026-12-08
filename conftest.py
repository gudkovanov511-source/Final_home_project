import pytest
import os
import configparser
import allure
from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.auth_page import AuthPage


load_dotenv()


@pytest.fixture(scope="session")
def browser():
    with allure.step("Запустить браузер Chrome"):
        browser = webdriver.Chrome()
    browser.implicitly_wait(4)
    browser.maximize_window()

    yield browser
    with allure.step("Закрыть браузер Chrome"):
        browser.quit()


@pytest.fixture
def authorized_page(browser):
    with allure.step("Авторизироваться в Weeek"):
        auth_page = AuthPage(browser)
        auth_page.go()
        auth_page.login_as(
            os.getenv("WEEEK_EMAIL"), os.getenv("WEEEK_PASSWORD"))

    config = configparser.ConfigParser()
    config.read('conf.ini')
    expected_url = config.get('ui', 'ui_url')

    WebDriverWait(browser, 10).until(
        EC.url_to_be(expected_url)
    )

    return auth_page
