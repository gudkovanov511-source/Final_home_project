import allure


@allure.epic("Weeek API")
@allure.feature("Управление досками")
@allure.story("Получение списка досок")
@allure.title("Проверка получения списка всех досок проекта")
@allure.severity(allure.severity_level.CRITICAL)
def test_get_all_boards(api_client, project_id):
    resp = api_client.get_all_boards(project_id)

    assert "boards" in resp


@allure.epic("Weeek API")
@allure.feature("Управление досками")
@allure.story("Получение списка досок")
@allure.title("Проверка получения списка всех досок проекта")
@allure.severity(allure.severity_level.CRITICAL)
def test_create_board(api_client, project_id):
    resp = api_client.create_new_board("Новая доска", project_id)
    board_id = resp["board"]["id"]

    assert resp["board"]["name"] == "Новая доска"
    assert resp["board"]["id"] != 0

    api_client.delete_board(board_id)


@allure.epic("Weeek API")
@allure.feature("Управление досками")
@allure.story("Получение списка досок")
@allure.title("Проверка получения списка всех досок проекта")
@allure.severity(allure.severity_level.NORMAL)
def test_delete_board(api_client, project_id):
    list_before = api_client.get_all_boards(project_id)
    resp = api_client.create_new_board("Новая доска", project_id)
    board_id = resp["board"]["id"]
    list_after = api_client.get_all_boards(project_id)

    assert len(list_after["boards"]) - len(list_before["boards"]) == 1

    api_client.delete_board(board_id)
    list_new = api_client.get_all_boards(project_id)

    assert len(list_before["boards"]) == len(list_new["boards"])
