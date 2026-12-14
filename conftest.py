import pytest
import os
import configparser
import allure
from pages.board_api import BoardApi
from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.auth_page import AuthPage
from test_data.data_provider import DataProvider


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


@pytest.fixture
def api_client():
    token = os.getenv("WEEEK_API_TOKEN")
    return BoardApi(token)


@pytest.fixture
def no_auth_client():
    return BoardApi(token="")


@pytest.fixture
def create_dummy_board(api_client):
    response = api_client.create_new_board("Dummy", 1)
    board_id = response["board"]["id"]
    yield board_id
    api_client.delete_board(board_id)


@pytest.fixture
def project_id():
    return int(os.getenv("WEEEK_PROJECT_ID"))


@pytest.fixture(scope="session")
def test_data():
    file_path = os.path.join(os.path.dirname(__file__), "test_data.json")
    return DataProvider(file_path)
