# 1. Базовый образ с конкретной версией
FROM python:3.11-slim

# 2. Оптимизация Python и Pip
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=off \
    PIP_DISABLE_PIP_VERSION_CHECK=on

# 3. Системный пользователь без прав root (UID 1000)
RUN useradd -m -u 1000 appuser

# 4. Рабочая директория и передача прав новому пользователю
WORKDIR /app
RUN chown appuser:appuser /app

# 5. Зависимости и устанавливка от имени appuser
COPY --chown=appuser:appuser requirements.txt .
RUN pip install --upgrade pip && \
    pip install -r requirements.txt

# 6. Копирование кода
COPY --chown=appuser:appuser . .

# 7. non-root пользователь для запуска
USER appuser

# 8. Порт и команда запуска
EXPOSE 8000
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]