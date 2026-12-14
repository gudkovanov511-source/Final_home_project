import allure


@allure.epic("Weeek API")
@allure.feature("Управление досками")
@allure.story("Получение списка досок")
@allure.title("Проверка получения списка всех досок проекта")
@allure.severity(allure.severity_level.CRITICAL)
def test_get_all_boards(api_client, project_id):
    resp = api_client.get_all_boards(project_id)

    with allure.step("проверяем, что в теле ответа есть доски"):
        assert "boards" in resp


@allure.epic("Weeek API")
@allure.feature("Управление досками")
@allure.story("Создание доски")
@allure.title("Проверка создания новой доски в проекте")
@allure.severity(allure.severity_level.CRITICAL)
def test_create_board(api_client, project_id, test_data):
    name = test_data.get_board_name()
    resp = api_client.create_new_board(name, project_id)
    board_id = resp["board"]["id"]

    with allure.step(
         "проверяем, что в теле ответа отражается верное название доски"):
        assert resp["board"]["name"] == name
    with allure.step("проверяем, что id не равно 0"):
        assert resp["board"]["id"] != 0

    api_client.delete_board(board_id)


@allure.epic("Weeek API")
@allure.feature("Управление досками")
@allure.story("Удаление доски")
@allure.title("Проверка удаления доски")
@allure.severity(allure.severity_level.NORMAL)
def test_delete_board(api_client, project_id, test_data):
    list_before = api_client.get_all_boards(project_id)
    name = test_data.get_board_name()
    resp = api_client.create_new_board(name, project_id)
    board_id = resp["board"]["id"]
    list_after = api_client.get_all_boards(project_id)

    with allure.step("Проверяем, что список досок стал больше на 1"):
        assert len(list_after["boards"]) - len(list_before["boards"]) == 1

    api_client.delete_board(board_id)
    list_new = api_client.get_all_boards(project_id)

    with allure.step(
        "Проверяем, что после удаления длина списка стала такой же,"
         " как до создания новой доски"):
        assert len(list_before["boards"]) == len(list_new["boards"])
