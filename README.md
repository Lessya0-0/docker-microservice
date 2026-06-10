
## Функционал
- **Структурирование логов:** Преобразование сырых строк логов в форматированный JSON (извлечение timestamp, level, service, message).
- **Оценка критичности:** Автоматическое определение `is_critical` для уровней ERROR и CRITICAL.
- **Пакетная аналитика:** Эндпоинт для массовой обработки массива логов с выдачей статистики.
- **Healthcheck:** Эндпоинт `/health` для оркестраторов (Docker/Kubernetes).

## Технологический стек
- **Language:** Python 3.11
- **Framework:** FastAPI + Uvicorn
- **Testing:** Pytest + HTTPX
- **Containerization:** Docker, Docker Compose
- **Security:** Non-root user execution (`appuser`, UID 1000)

## Запуск

1. Клонируйте репозиторий.
2. Создайте файл конфигурации из шаблона:
   ```cmd
   copy .env.example .env