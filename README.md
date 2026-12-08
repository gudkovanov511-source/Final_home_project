# Final_home_project

## Шаблон для автоматизирования в python

### Шаги:
1. Склонировать проект 'git clone https://github.com/gudkovanov511-source/Final_home_project.git'
2. Установить все зависимости 'pip install -r requirements.txt'
3. Создать файл .env в корне проекта и заполнить его необходимыми данными
(WEEEK_NAME, WEEEK_EMAIL, WEEEK_PASSWORD)
4. Запустить тесты с генерацией данных для Allure:
'pytest --alluredir=allure-result'
5. Сгенерировать HTML-отчет 'allure generate allure-result -o allure-report'
6. Открыть отчет в браузере 'allure open allure-report'

### Стек:
- pytest
- selenium
- requests
- allure
- config

### Структура:
- ./tests - тесты
- ./pages - описание страниц
- ./api - хелперы для работы с API
- ./db - хелперы для работы с DB

### Полезные ссылки
- [подсказка по markdown](https://www.markdownguide.org/basic-syntax/)
