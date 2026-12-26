import pathlib

BT = "`" * 3

guide_md = (
    "# Как использовать Demo API\n\n"
    "## Предусловия\n\n"
    "- Установлен Python 3.9 или выше\n"
    "- Установлен pip\n\n"
    "## Установка зависимостей\n\n"
    f"{BT}bash\n"
    "pip install fastapi uvicorn\n"
    f"{BT}\n\n"
    "## Запуск сервера\n\n"
    f"{BT}bash\n"
    "uvicorn main:app --reload\n"
    f"{BT}\n\n"
    "Флаг `--reload` включает автоперезагрузку при изменении кода — удобно при разработке.\n\n"
    "## Проверка работы\n\n"
    "Откройте в браузере http://localhost:8000/docs. Вы увидите интерактивную документацию Swagger UI, где можно:\n\n"
    "- посмотреть список всех эндпоинтов;\n"
    "- развернуть любой метод и увидеть параметры;\n"
    "- нажать «Try it out» и отправить тестовый запрос;\n"
    "- получить ответ в формате JSON.\n\n"
    "## Пример запроса\n\n"
    "Получить элемент с id=1:\n\n"
    f"{BT}bash\n"
    "curl http://localhost:8000/items/1\n"
    f"{BT}\n\n"
    "Ожидаемый ответ:\n\n"
    f"{BT}json\n"
    '{"item_id": 1, "name": "Demo item"}\n'
    f"{BT}\n\n"
    "## Что делать, если что-то не работает\n\n"
    "- **Порт 8000 уже занят** — добавьте флаг `--port 8001` к команде запуска.\n"
    "- **ModuleNotFoundError: No module named 'fastapi'** — проверьте, что вы в том же окружении, где устанавливали зависимости (`pip list` покажет список пакетов).\n"
    "- **404 Not Found** — проверьте путь в URL. Доступные эндпоинты: `/` и `/items/{item_id}`.\n"
)

arch_md = (
    "# Архитектура проекта\n\n"
    "Схема взаимодействия компонентов:\n\n"
    f"{BT}mermaid\n"
    "graph LR\n"
    "    A[Клиент] -->|HTTP| B[FastAPI]\n"
    "    B --> C[Обработка запроса]\n"
    "    C --> D[Ответ JSON]\n"
    "    D --> A\n"
    f"{BT}\n"
)
pathlib.Path("docs/architecture.md").write_text(arch_md, encoding="utf-8")

pathlib.Path("docs/api-guide.md").write_text(guide_md, encoding="utf-8")
print("OK")
