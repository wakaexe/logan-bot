#!/usr/bin/env python3
"""
Скрипт автоматической подготовки к деплою
Запусти: python deploy.py
"""

import os
import shutil
import zipfile
from pathlib import Path

def prepare_for_deployment():
    """Подготовить все файлы для загрузки на хостинг"""
    
    print("🚀 Подготовка к деплою...\n")
    
    # 1. Проверяем что все файлы на месте
    required_files = [
        'bot/main.py',
        'bot/cogs',
        'web/app.py',
        'web/templates',
        'shared/database.py',
        'shared/config.py',
        'requirements.txt',
        '.env'
    ]
    
    print("📁 Проверка файлов...")
    missing = []
    for file in required_files:
        if not os.path.exists(file):
            missing.append(file)
    
    if missing:
        print(f"❌ Отсутствуют файлы: {missing}")
        return False
    print("✅ Все файлы на месте\n")
    
    # 2. Обновляем requirements.txt
    print("📦 Обновление requirements.txt...")
    required_packages = [
        'discord.py==2.3.2',
        'Flask==3.0.0',
        'SQLAlchemy==2.0.23',
        'python-dotenv==1.0.0',
        'requests==2.31.0',
        'aiohttp==3.9.1',
        'gunicorn==21.2.0',
        'Pillow==10.1.0',
        'humanize==4.9.0',
        'pytz==2023.3'
    ]
    
    with open('requirements.txt', 'w') as f:
        f.write('\n'.join(required_packages))
    print("✅ requirements.txt обновлен\n")
    
    # 3. Создаем .gitignore если нет
    if not os.path.exists('.gitignore'):
        print("📝 Создание .gitignore...")
        gitignore_content = """# Environment variables
.env

# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg

# Database
*.db
*.sqlite
*.sqlite3

# IDE
.vscode/
.idea/
*.swp
*.swo
*~

# Logs
*.log

# OS
.DS_Store
Thumbs.db
"""
        with open('.gitignore', 'w') as f:
            f.write(gitignore_content)
        print("✅ .gitignore создан\n")
    
    # 4. Проверяем .env
    print("🔑 Проверка .env...")
    with open('.env', 'r') as f:
        env_content = f.read()
    
    if 'your_discord_client_secret' in env_content:
        print("⚠️  ВНИМАНИЕ: В .env еще не введен DISCORD_CLIENT_SECRET!")
        print("   Получи его на https://discord.com/developers/applications")
        print("   OAuth2 → Client Secret → Copy")
    else:
        print("✅ .env настроен\n")
    
    # 5. Создаем README.md для GitHub
    print("📝 Создание README.md...")
    readme = """# 🛡️ Logan - Discord Bot

Многофункциональный бот для модерации Discord серверов.

## Возможности

### 🤖 Бот:
- Модерация (warn, kick, ban, timeout, clear)
- Иерархия модераторов (Developer → Head Mod → Moderator)
- Авто-создание ролей
- Система уровней с красивыми карточками
- Экономика (баланс, работа, магазин)
- Мини-игры (8ball, coinflip, dice, rps, trivia, slots)
- Тикеты поддержки
- Автомодерация (спам, капс, слова, инвайты)
- Логирование

### 🌐 Веб-панель:
- Управление серверами
- Статистика
- Управление тикетами
- Настройки автомода
- Управление модераторами

## Установка

```bash
pip install -r requirements.txt
python bot/main.py
python -m web.app
```

## Технологии
- Python 3.11+
- discord.py 2.3+
- Flask
- SQLAlchemy
- TailwindCSS

## Автор
Создан для управления Discord сообществами.
"""
    with open('README.md', 'w', encoding='utf-8') as f:
        f.write(readme)
    print("✅ README.md создан\n")
    
    # 6. Архивируем все для загрузки
    print("📦 Создание архива для загрузки...")
    zip_name = 'logan-bot-deploy.zip'
    
    with zipfile.ZipFile(zip_name, 'w', zipfile.ZIP_DEFLATED) as zipf:
        for root, dirs, files in os.walk('.'):
            # Исключаем ненужные папки
            dirs[:] = [d for d in dirs if d not in ['__pycache__', '.git', 'venv', '.venv', 'env']]
            
            for file in files:
                if file.endswith(('.pyc', '.pyo', '.db', '.sqlite')):
                    continue
                
                file_path = os.path.join(root, file)
                arcname = file_path
                zipf.write(file_path, arcname)
    
    print(f"✅ Архив создан: {zip_name}\n")
    
    # 7. Инструкция по деплою
    print("="*60)
    print("🎉 ПОДГОТОВКА ЗАВЕРШЕНА!")
    print("="*60)
    print("\nСледующие шаги:")
    print("\n1️⃣  Вариант A - PythonAnywhere (ПРОСТОЙ):")
    print("   • Зайди на https://www.pythonanywhere.com")
    print("   • Создай аккаунт")
    print("   • Загрузи файл 'logan-bot-deploy.zip'")
    print("   • Разархивируй: unzip logan-bot-deploy.zip")
    print("   • Смотри PYTHONANYWHERE_DEPLOY.md")
    
    print("\n2️⃣  Вариант B - Railway + Render:")
    print("   • Создай GitHub репозиторий")
    print("   • Загрузи туда код: git push")
    print("   • Railway для бота")
    print("   • Render для сайта")
    print("   • Смотри DEPLOY_GUIDE.md")
    
    print("\n3️⃣  Архив готов для загрузки:")
    print(f"   📦 {os.path.abspath(zip_name)}")
    
    print("\n" + "="*60)
    
    return True

if __name__ == '__main__':
    prepare_for_deployment()
