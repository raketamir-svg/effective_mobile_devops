# Effective Mobile DevOps Project (Production Ready)

## Особенности реализации
Проект доработан с учетом эксплуатационных требований:
* **Healthchecks**: Настроены проверки состояния сервисов для стабильного старта[cite: 112].
* **Resource Limits**: Установлены лимиты CPU и RAM для предотвращения сбоев хоста.
* **Security Hardening**: Контейнеры работают от не-root пользователя, ограничены привилегии [cite: 124-127].
* **Modular Nginx**: Конфигурация вынесена в `conf.d`, сохраняя базовые настройки образа[cite: 22].

## Схема взаимодействия
User -> Nginx (80) -> Docker Network -> Backend (8080) [cite: 60, 113]

## Запуск и проверка
1. `docker compose up -d --build`
2. `curl http://localhost`
