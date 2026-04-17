# Quick Setup Guide - Hierarchy System

## 1. Настройка Developer ID

Отредактируйте `.env`:
```env
DISCORD_OWNER_ID=123456789012345678  # Ваш Discord ID
```

## 2. Инициализация Базы Данных

```bash
# Создать таблицы
python -c "from shared.database import init_db; init_db()"
```

## 3. Первый Запуск

```bash
# Запустить бота
python bot/main.py

# Запустить веб-панель (в другом терминале)
python -m web.app
```

## 4. Назначение Head Moderator

В Discord (только Developer):
```
/set-head-mod @username
```

## 5. Head Moderator назначает Moderators

В Discord:
```
/add-mod @username
```

Или через веб-панель `/head-mod/mods`

## 6. Проверка Иерархии

```
/mods-list
```

## 7. Просмотр Логов

Discord:
```
/mod-logs
/mod-logs @username
```

Веб-панель:
- Developer: `/admin/logs`
- Head Mod: `/head-mod/logs`

## URL Панели Управления

| URL | Доступ | Описание |
|-----|--------|----------|
| `/` | Всех | Логин через Discord |
| `/dashboard` | Владельцы серверов | Управление серверами |
| `/admin` | Developer only | Полный доступ |
| `/admin/mods` | Developer only | Управление модераторами |
| `/admin/logs` | Developer only | Все системные логи |
| `/head-mod` | Head Mod + Dev | Панель главного мода |
| `/head-mod/mods` | Head Mod + Dev | Управление обычными модами |
| `/head-mod/logs` | Head Mod + Dev | Логи по серверам |

## Права Доступа

```
Developer (Ваш ID)
├── /admin (полный доступ)
├── /admin/mods (управление всеми модами)
├── /admin/logs (все логи)
└── /head-mod (тоже доступно)

Head Moderator
├── /head-mod (лимитированный доступ)
├── /head-mod/mods (только обычные моды)
└── /head-mod/logs (только свои серверы)

Moderator
└── Только Discord команды (нет веб-доступа)
```

## Команды для Тестирования

```bash
# Проверка роли
/mods-list

# Назначение
/set-head-mod @user1  # Developer
/add-mod @user2       # Head Mod или Developer

# Модерация (все модераторы)
/warn @user reason
/kick @user reason

# Логи
/mod-logs
/mod-logs @user1
```

## Устранение Неполадок

**"Only Developer can use this command"**
- Проверьте DISCORD_OWNER_ID в .env
- Перезапустите бота после изменения

**"Not authorized" в веб-панели**
- Убедитесь что вы назначены Head Mod через Discord
- Проверьте /mods-list

**Ошибки БД**
```bash
# Пересоздать таблицы
python -c "from shared.database import init_db; init_db()"
```

## Безопасность

⚠️ **ВАЖНО:**
1. Никому не сообщайте свой DISCORD_OWNER_ID
2. Head Moderator может назначать/снимать обычных модераторов
3. Все действия логируются в `moderator_actions`
4. Developer может быть только один (по DISCORD_OWNER_ID)

## Поддержка

Если возникли проблемы:
1. Проверьте логи бота
2. Проверьте подключение к БД
3. Убедитесь что все cogs загружены (`hierarchy.py`)
