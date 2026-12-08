import configparser
import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.remote.webelement import WebElement


class AuthPage:

    def __init__(self, driver: WebDriver):
        self.__driver = driver
        self.__wait = WebDriverWait(self.__driver, 10)
        config = configparser.ConfigParser()
        config.read('conf.ini')
        self.__url = config.get('ui', 'ui_auth_url')

    @allure.step("Приводим браузер на страницу авторизации")
    def go(self):
        self.__driver.get(self.__url)

    @allure.step("Вводим почту и пароль, совершаем вход")
    def login_as(self, email: str, password: str):
        # Ожидаем полявление поля ввода логина name="email"
        log: WebElement = self.__wait.until(
            EC.presence_of_element_located(
                (By.CSS_SELECTOR, "input[name='email']"))
        )
        # Вводим логин
        log.send_keys(email)
        # Ожидаем появление поля ввода пароля
        pas: WebElement = self.__wait.until(
            EC.presence_of_element_located(
                (By.CSS_SELECTOR, "input[name='password']"))
        )
        # Вводим пароль
        pas.send_keys(password)
        # Нажимаем кнопку подтверждения авторизации .button__text
        self.__wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, ".button__text"))
        ).click()

    @allure.step("Получение корректного URL")
    def get_current_url(self):
        return self.__driver.current_url
