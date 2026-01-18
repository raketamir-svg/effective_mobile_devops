# Effective Mobile DevOps Task

## Описание проекта
Реализация связки Nginx (Reverse Proxy) и Python Backend в изолированных Docker-контейнерах [cite: 5-6, 113].

## Архитектура
* **Backend**: Python http.server на порту 8080 (доступен только внутри сети Docker) [cite: 10, 16-17].
* **Nginx**: Принимает запросы на порту 80 и проксирует их на backend [cite: 18-21].

## Инструкция по запуску [cite: 111]
1. Установите Docker и Docker Compose.
2. Запустите проект командой:
   ```bash
   docker compose up -d --build
   ```

## Проверка работоспособности [cite: 112]
Выполните команду:
```bash
curl http://localhost
```
Ожидаемый ответ: "Hello from Effective Mobile!" [cite: 45]
