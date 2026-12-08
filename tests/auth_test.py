import os
import configparser
import allure
from dotenv import load_dotenv
from pages.main_page import MainPage

load_dotenv()


@allure.epic("Weeek Web")
@allure.title("Авторизация")
@allure.feature("Профиль пользователя")
@allure.story("Успешный вход, просмотр данных")
@allure.severity(allure.severity_level.CRITICAL)
def test_auth(authorized_page, browser):
    config = configparser.ConfigParser()
    config.read('conf.ini')
    expected_url = config.get('ui', 'ui_url')

    main_data = MainPage(browser)
    main_data.open_profile_menu()
    my_name = main_data.get_user_name()
    my_email = main_data.get_user_email()

    with allure.step("Проверяем, что мы вышли на страницу с задачами"):
        assert authorized_page.get_current_url() == expected_url
    with allure.step("Проверка имени пользователя"):
        assert my_name == os.getenv("WEEEK_NAME")
    with allure.step("Проверка почты пользователя"):
        assert my_email == os.getenv("WEEEK_EMAIL")
