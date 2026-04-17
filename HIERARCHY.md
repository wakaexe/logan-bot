# Moderator Hierarchy System

## Иерархия Ролей

```
┌─────────────────────────────────────┐
│  👑 DEVELOPER (Технический Админ)   │  ← Только 1 человек (DISCORD_OWNER_ID)
│  • Полный доступ ко всему           │
│  • Назначает/снимает Head Moderator │
│  • Доступ к /admin панели           │
└──────────────────┬──────────────────┘
                   │
┌──────────────────▼──────────────────┐
│  ⭐ HEAD MODERATOR (Главный Мод)   │  ← Назначается Developer
│  • Управляет обычными модераторами │
│  • Доступ к /head-mod панели       │
│  • Команды модерации               │
└──────────────────┬──────────────────┘
                   │
┌──────────────────▼──────────────────┐
│  🛡️ MODERATOR (Модератор)         │  ← Назначается Head Moderator
│  • Использует команды модерации    │
│  • Нет доступа к панели            │
│  • Может модерировать обычных      │
└─────────────────────────────────────┘
```

## Discord Команды по Уровням

### Только Developer:
| Команда | Описание |
|---------|----------|
| `/set-head-mod @user` | Назначить Главного Модератора |
| `/remove-head-mod @user` | Снять Главного Модератора |

### Developer + Head Moderator:
| Команда | Описание |
|---------|----------|
| `/add-mod @user` | Назначить Модератора |
| `/remove-mod @user` | Снять Модератора |
| `/mods-list` | Список всех модераторов |
| `/mod-logs [@user]` | Логи действий модератора |

### Все Модераторы (Developer, Head Mod, Moderator):
| Команда | Описание |
|---------|----------|
| `/warn @user [reason]` | Выдать предупреждение |
| `/kick @user [reason]` | Кикнуть пользователя |
| `/ban @user [reason]` | Забанить пользователя |
| `/timeout @user <duration> [reason]` | Выдать таймаут |
| `/clear <amount> [@user]` | Очистить сообщения |
| `/lock [#channel]` | Заблокировать канал |
| `/unlock [#channel]` | Разблокировать канал |
| `/slowmode <seconds> [#channel]` | Установить слоумод |

## Правила Иерархии

### Кто кого может модерировать:

| Модератор | Может модерировать | НЕ может модерировать |
|-----------|-------------------|----------------------|
| **Developer** | Всех (включая Head Mods) | - |
| **Head Moderator** | Moderator, обычных юзеров | Developer, других Head Mods |
| **Moderator** | Только обычных юзеров | Developer, Head Mods, других Moderators |

### Примеры:
- Developer может забанить Head Moderator
- Head Moderator может кикнуть Moderator
- Moderator НЕ может кикнуть другого Moderator
- Moderator НЕ может использовать команды на Head Moderator

## Веб-Панель Доступ

### /admin (Developer Only)
- Полная статистика по всем серверам
- Управление всеми модераторами (включая Head Mods)
- Просмотр ВСЕХ логов
- Системные настройки

### /head-mod (Head Moderator + Developer)
- Управление только обычными Moderators
- Просмотр логов своих серверов
- Добавление/удаление Moderators

### Обычный Moderator
- НЕТ доступа к веб-панели
- Только Discord команды

## Настройка Developer ID

В `.env` файл:
```env
DISCORD_OWNER_ID=123456789012345678  # Ваш Discord ID
```

Как получить свой ID:
1. В Discord включите Developer Mode (Settings → Advanced)
2. ПКМ по своему профилю → Copy User ID

## База Данных

### Таблица `moderator_roles`
```sql
guild_id    - ID сервера
user_id     - ID модератора
role_type   - 'head_mod' или 'moderator'
assigned_by - Кто назначил
```

### Таблица `moderator_actions`
Логирует ВСЕ действия модераторов:
- Кто действовал
- Какая роль была у действующего
- Какое действие
- Кто был целью
- Причина
- Время

## Безопасность

1. **Developer** - храните свой Discord ID в секрете
2. **Head Moderator** - назначайте только доверенных людей
3. **Иерархия** - всегда проверяйте перед действиями
4. **Логи** - все действия записываются и видны в `/mod-logs`

## Проверка роли в коде

```python
# Пример использования в cog
def get_user_role(self, guild_id: int, user_id: int) -> str:
    if self.is_developer(user_id):
        return 'developer'
    # ... проверка в БД
    return role_type  # 'head_mod', 'moderator', или None

def can_moderate_target(self, interaction, target) -> bool:
    mod_role = self.get_user_role(guild_id, mod_id)
    target_role = self.get_user_role(guild_id, target_id)
    
    if mod_role == 'developer':
        return True
    if mod_role == 'head_mod' and target_role not in ['developer', 'head_mod']:
        return True
    if mod_role == 'moderator' and not target_role:
        return True
    return False
```
