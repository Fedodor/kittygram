# Kittygram · каталог кошек

Минимальный API на Django REST Framework. Одна функция обрабатывает просмотр списка и добавление кошки. Сериализатор проверяет имя и окрас, год рождения можно опустить.

## Локальный запуск

Для воспроизведения учебного проекта используй Python 3.10 и SQLite. Команды рассчитаны на Bash. В PowerShell активируй окружение командой `.venv\Scripts\Activate.ps1`.

```bash
git clone https://github.com/Fedodor/kittygram.git
cd kittygram
python3.10 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

В другом терминале добавь запись и проверь ответ.

```bash
curl -X POST http://127.0.0.1:8000/cats/ -H 'Content-Type: application/json' \
  -d '{"name":"Мята","color":"серый","birth_year":2020}'
curl http://127.0.0.1:8000/cats/
```

## Проверка

Выполни `python manage.py test cats`. Тесты проверяют создание, чтение списка и отказ при отсутствии обязательного поля.
