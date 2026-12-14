import json


class DataProvider:
    def __init__(self, file_path: str):
        with open(file_path, "r", encoding="utf-8") as f:
            self.__data = json.load(f)

    def get_board_name(self) -> str:
        return self.__data["board"]["name"]

    def get_board_updated_name(self) -> str:
        return self.__data["board"]["updated_name"]

    def get_user_name(self) -> str:
        return self.__data["user"]["name"]

    def get_user_email(self) -> str:
        return self.__data["user"]["email"]
