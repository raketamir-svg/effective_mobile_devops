FROM python:3.11-slim

# Указываем WORKDIR
WORKDIR /app

# Безопасность: запуск не от root
RUN useradd -m appuser
USER appuser

# Копируем код
COPY --chown=appuser:appuser app.py .

# Документируем порт
EXPOSE 8080

# Запуск приложения
CMD ["python", "app.py"]
