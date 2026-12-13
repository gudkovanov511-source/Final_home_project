import allure
import requests


BASE_URL = "https://api.weeek.net/public/v1"


class BoardApi:

    def __init__(self, token):
        self.__token = token
        self.__headers = {}
        if self.__token:
            self.__headers["Authorization"] = f"Bearer {self.__token}"

    @allure.step("Получаем список всех досок")
    def get_all_boards(self, project_id: int) -> dict:
        url = f"{BASE_URL}/tm/boards"
        params = {"projectId": project_id}

        response = requests.get(url, headers=self.__headers, params=params)
        return response.json()

    @allure.step("Создаём новую доску с именем {name} в проекте {project_id}")
    def create_new_board(self, name: str, project_id: int) -> dict:
        url = f"{BASE_URL}/tm/boards"
        body = {
                  "name": name,
                  "projectId": project_id
        }
        response = requests.post(url, headers=self.__headers, json=body)
        return response.json()

    @allure.step("Удаляем доску {board_id}")
    def delete_board(self, board_id: int) -> dict:
        url = f"{BASE_URL}/tm/boards/{board_id}"
        response = requests.delete(url, headers=self.__headers)
        return response.json()["success"]
