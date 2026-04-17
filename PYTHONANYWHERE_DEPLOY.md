# 🚀 ДЕПЛОЙ НА PYTHONANYWHERE (ПОЛНОСТЬЮ БЕСПЛАТНО)

## Преимущества:
✅ Всё на одном сервисе (бот + сайт + БД)
✅ Никогда не отключается
✅ Не требует карты
✅ Простая настройка

## ШАГ 1: Регистрация (2 минуты)

1. Открой https://www.pythonanywhere.com
2. Нажми "Start running Python online in less than a minute"
3. Введи:
   - Username: `loganbot` (или любой)
   - Email: твоя почта
   - Password: придумай пароль
4. Нажми "Create account"
5. Проверь почту и подтверди

## ШАГ 2: Загрузка файлов (5 минут)

1. После входа нажми "Files" (вверху)
2. Нажми "Upload a file" (справа)
3. Выбери и загрузи по очереди ВСЕ файлы из папки `DS BOT + SITE`:
   - bot/
   - web/
   - shared/
   - requirements.txt
   - .env

**ИЛИ проще - через Git:**

1. Открой "Consoles" → "Bash"
2. Введи:
```bash
# Установи git если нужно
pip install --user gitpython

# Клонируй свой репозиторий (если есть)
# ИЛИ создай новый:
mkdir ~/logan-bot
```

## ШАГ 3: Установка зависимостей (3 минуты)

1. В "Consoles" → "Bash" введи:
```bash
cd ~/logan-bot  # или куда загрузил
pip install --user -r requirements.txt
```

Жди пока установится (5 минут)

## ШАГ 4: Настройка бота (авто-запуск)

1. Перейди в "Tasks" (вверху меню)
2. Нажми "Create a new scheduled task"
3. Заполни:
   - **Command:** `python /home/ТВОЙ_НИК/logan-bot/bot/main.py`
   - **Hour:** 0 (полночь)
   - **Enabled:** ✅
4. Нажми "Create"

## ШАГ 5: Настройка веб-панели (Flask)

1. Перейди в "Web" (вверху)
2. Нажми "Add a new web app"
3. Выбери "Flask"
4. Выбери Python 3.11
5. В "WSGI configuration file" замени содержимое на:

```python
import sys
path = '/home/ТВОЙ_НИК/logan-bot'
if path not in sys.path:
    sys.path.insert(0, path)

from web.app import app as application
```

6. Нажми "Reload" (зелёная кнопка)

## ШАГ 6: Переменные окружения (ВАЖНО!)

1. Перейди в "Files" → открой `.env`
2. Убедись что там твой токен:
```
DISCORD_BOT_TOKEN=MTQ5NDc0OTUxMTA2OTk5MTExNQ.GSuBSx.AQajoxcXRKY6xBMoir_C5kYpUeF5EPo9fgqQ_k
DISCORD_OWNER_ID=1494749511069991115
DATABASE_URL=sqlite:///bot.db
```

## ШАГ 7: Запуск

1. В "Consoles" → "Bash":
```bash
# Запусти бота прямо сейчас
python ~/logan-bot/bot/main.py
```

2. Бот должен написать "Bot logged in as Logan#7905"

3. Веб-панель уже работает по ссылке: `ТВОЙ_НИК.pythonanywhere.com`

## ✅ ГОТОВО!

Бот работает 24/7, сайт доступен всегда, БД не пропадает.

## Перезапуск (если нужно)

1. Web → Reload (перезапустить сайт)
2. Consoles → Bash → запустить `python ~/logan-bot/bot/main.py` (перезапустить бота)

## Логи (если ошибки)

1. Web → "Error log" и "Access log"
2. Consoles → "Bash" → там видно ошибки бота
