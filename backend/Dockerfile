FROM python:3.11-slim
WORKDIR /app
# Установка curl для проверки здоровья и базовый hardening
RUN apt-get update && apt-get install -y --no-install-recommends curl     && rm -rf /var/lib/apt/lists/*     && useradd -m appuser [cite: 73, 127]
USER appuser
COPY --chown=appuser:appuser app.py .
EXPOSE 8080
CMD ["python", "app.py"]
