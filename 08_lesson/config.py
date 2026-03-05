"""Конфигурационные данные для API‑тестов."""

BASE_URL = 'https://app.yougile.com'  # Замените на актуальный URL
API_PREFIX = '/api-v2'

# Данные для авторизации (заполните перед запуском тестов)
API_TOKEN = ''  # Укажите ваш API‑токен
COMPANY_ID = ''  # Укажите ID компании

# Заголовки для запросов
HEADERS = {
    'Content-Type': 'application/json',
    'Authorization': f'Bearer {API_TOKEN}'
}


Что нужно заполнить наставнику:

API_TOKEN — ваш API‑токен Yougile;

COMPANY_ID — ID вашей компании в Yougile.