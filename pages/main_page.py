import allure
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

PROFILE_BUTTON = (By.CSS_SELECTOR, "button div.Dm")
USER_NAME = (By.CSS_SELECTOR, ".Fmc")
USER_EMAIL = (By.CSS_SELECTOR, ".Gmc")


class MainPage:

    def __init__(self, driver: WebDriver):
        self.__driver = driver
        self.__wait = WebDriverWait(self.__driver, 10)

    @allure.step("Открываем меню профиля")
    def open_profile_menu(self):
        self.__wait.until(
            EC.element_to_be_clickable(PROFILE_BUTTON)).click()

    @allure.step("Находим имя пользователя")
    def get_user_name(self):
        name_element = self.__wait.until(
            EC.presence_of_element_located(USER_NAME)
        )
        return name_element.text.strip()

    @allure.step("Находим почту пользователя")
    def get_user_email(self):
        email_element = self.__wait.until(
            EC.presence_of_element_located(USER_EMAIL)
        )
        return email_element.text
