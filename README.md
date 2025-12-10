# Чому без async

Тут один HTTP-запит і один масовий INSERT у БД. Асинхронність майже не дає виграшу для цього лінійного сценарію, тому залишено просту синхронну реалізацію.

# Population by Region (Docker Compose)

Cервіс на Python, що завантажує дані про населення країн, зберігає їх у Postgres та виводить агреговані дані по регіонах одним SQL-запитом.

## Запуск

```bash
git clone <repo_url>
cd population
docker-compose up get_data
docker-compose up print_data
```

## Налаштування

- `SOURCE` — джерело даних: `wiki` (за замовчуванням) або `stat` для statisticstimes.com.
- Змінювати `SOURCE` в docker-compose.yml файлі.

## Що робить

- `get_data`: скачує HTML, парсить таблицю, очищає та завантажує дані у таблицю `countries`.
- `print_data`: одним SQL-запитом агрегує по регіонах і виводить:
  - назва регіону
  - сумарне населення
  - найбільша країна + населення
  - найменша країна + населення

## Технології

- Python 3.12 (requests, BeautifulSoup, psycopg2)
- Postgres 16 (docker-compose піднімає автоматично)
