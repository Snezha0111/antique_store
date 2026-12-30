# antique_store
Курсовой проект по серверной разработке по теме "Интернет-магазин антиквариата". Написать серверную часть веб-приложения (REST API) на Django и Django REST framework (DRF).

## Стек и версии

- Python 3.12.2
- Django 6.1.4
- Django REST framework 3.18.3
- django-simple-history 3.13.0
- django-import-export 4.4.8
- tablib 3.10.0
- SQLite3 

## Команды
команды для поднятия проекта (добавлю позже)

1. `python -m venv venv` - команда для создания виртуального окружения.
2. `pip install -r requirements.txt` - команда для установки пакетов, используемых в проекте, из файла requirements.txt.
3. `python manage.py migrate` - команда для создания пустого файла базы данных db.sqlite3 с готовой структурой таблиц.
4. `python manage.py seed_data` - команда для добавления демо-данных в БД для проверки. Этой командой созданется 11 товаров и 2 пользователя.
5. `python manage.py createsuperuser`- команда для создания пользователя администратора
6. `python manage.py test antique.tests` - команда для запуска тестов (п2.1) 
...

## Алгоритм запуска приложения