"""Конфигурационные данные для API‑тестов."""

BASE_URL = 'https://ru.yougile.com/api-v2'  # Замените на актуальный URL
API_PREFIX = '/api-v2'

# Данные для авторизации (заполните перед запуском тестов)
API_TOKEN = '1JBOZPbU5nSdfVhEK+3XsHVOHjQ1vYjSScbnwSX6O1+mCNyZvZSLlhoCEWsq0ia-'  # Укажите ваш API‑токен
COMPANY_ID = '16c841cb-6acd-4511-9715-55d765f09d65'  # Укажите ID компании

# Заголовки для запросов
HEADERS = {
    'Content-Type': 'application/json',
    'Authorization': f'Bearer {API_TOKEN}'
}



