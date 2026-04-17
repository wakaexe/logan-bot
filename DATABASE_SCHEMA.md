# Database Schema Documentation

## Tables Overview

### Core Tables

#### `guild_settings`
Base guild configuration table.
- `id` (PK) - Auto increment
- `guild_id` (BigInt, Unique) - Discord guild ID
- `guild_name` (String 100) - Guild name
- `greeting_enabled` (Boolean) - Welcome messages enabled
- `greeting_channel_id` (BigInt) - Welcome channel
- `greeting_message` (Text) - Welcome message template
- `modlog_enabled` (Boolean) - Mod log enabled
- `modlog_channel_id` (BigInt) - Mod log channel
- `extra_settings` (Text/JSON) - Additional settings
- `created_at`, `updated_at` (DateTime)

#### `warnings`
User warning records.
- `id` (PK)
- `guild_id` (FK) → guild_settings.guild_id
- `user_id` (BigInt) - Target user
- `user_name` (String 100)
- `moderator_id` (BigInt)
- `moderator_name` (String 100)
- `reason` (Text)
- `created_at` (DateTime)

#### `audit_log`
All moderation actions log.
- `id` (PK)
- `guild_id` (BigInt, Indexed)
- `action_type` (String 50) - warn, kick, ban, mute, etc.
- `target_user_id` (BigInt)
- `target_user_name` (String 100)
- `moderator_id` (BigInt)
- `moderator_name` (String 100)
- `reason` (Text)
- `details` (Text/JSON) - Additional data
- `created_at` (DateTime)

---

### Economy Tables

#### `user_economy`
User wallet and bank balance.
- `id` (PK)
- `guild_id` (BigInt, Indexed)
- `user_id` (BigInt, Indexed)
- `user_name` (String 100)
- `wallet` (Int, default=0)
- `bank` (Int, default=0)
- `last_daily` (DateTime) - Last daily claim
- `created_at`, `updated_at` (DateTime)

#### `shop_items`
Server shop items.
- `id` (PK)
- `guild_id` (BigInt, Indexed)
- `item_id` (String 50) - Unique identifier
- `item_name` (String 100)
- `description` (Text)
- `price` (Int)
- `role_id` (BigInt) - Optional role reward
- `stock` (Int, default=-1) - -1 = unlimited
- `enabled` (Boolean, default=True)
- `created_at`, `updated_at` (DateTime)

#### `inventory_items`
User purchased items.
- `id` (PK)
- `guild_id` (BigInt, Indexed)
- `user_id` (BigInt, Indexed)
- `item_name` (String 100)
- `item_id` (String 50)
- `quantity` (Int, default=1)
- `purchase_price` (Int)
- `created_at` (DateTime)

---

### Leveling Tables

#### `user_levels`
User XP and level tracking.
- `id` (PK)
- `guild_id` (BigInt, Indexed)
- `user_id` (BigInt, Indexed)
- `user_name` (String 100)
- `xp` (Int, default=0)
- `level` (Int, default=1)
- `total_messages` (Int, default=0)
- `last_message` (DateTime) - For cooldown
- `created_at`, `updated_at` (DateTime)

#### `level_rewards`
Role rewards for levels.
- `id` (PK)
- `guild_id` (BigInt, Indexed)
- `level` (Int)
- `role_id` (BigInt)
- `created_at` (DateTime)

---

### Ticket Tables

#### `tickets`
Support ticket tracking.
- `id` (PK)
- `guild_id` (BigInt, Indexed)
- `channel_id` (BigInt, Unique)
- `user_id` (BigInt)
- `user_name` (String 100)
- `status` (String 20) - open, closed
- `transcript` (Text/JSON) - Message history
- `created_at` (DateTime)
- `closed_at` (DateTime, nullable)
- `closed_by` (BigInt, nullable)

---

### AutoMod Tables

#### `automod_rules`
Auto moderation configuration.
- `id` (PK)
- `guild_id` (BigInt, Indexed)
- `rule_type` (String 50) - banned_words, spam, caps, invites, links
- `enabled` (Boolean, default=True)
- `action` (String 50) - warn, delete, mute, kick
- `threshold` (Int, default=3) - Violations before action
- `duration` (Int, default=0) - Seconds for timeout/mute
- `data` (Text/JSON) - Rule-specific data (word lists, etc.)
- `created_at`, `updated_at` (DateTime)

#### `automod_violations`
Violation tracking.
- `id` (PK)
- `guild_id` (BigInt, Indexed)
- `user_id` (BigInt, Indexed)
- `rule_type` (String 50)
- `message_content` (Text)
- `action_taken` (String 50)
- `created_at` (DateTime)

---

### Utility Tables

#### `reminders`
User reminders.
- `id` (PK)
- `user_id` (BigInt, Indexed)
- `channel_id` (BigInt)
- `guild_id` (BigInt, nullable)
- `message` (Text)
- `remind_at` (DateTime)
- `created_at` (DateTime)
- `is_sent` (Boolean, default=False)

---

### Welcome/Goodbye Tables

#### `welcome_config`
Welcome/goodbye configuration.
- `id` (PK)
- `guild_id` (BigInt, Unique)
- `welcome_enabled` (Boolean, default=False)
- `welcome_channel_id` (BigInt)
- `welcome_message` (Text)
- `welcome_embed` (Boolean, default=False)
- `welcome_color` (String 7, default='#00ff00')
- `goodbye_enabled` (Boolean, default=False)
- `goodbye_channel_id` (BigInt)
- `goodbye_message` (Text)
- `goodbye_embed` (Boolean, default=False)
- `goodbye_color` (String 7, default='#ff0000')
- `autorole_enabled` (Boolean, default=False)
- `autorole_id` (BigInt)
- `created_at`, `updated_at` (DateTime)

---

### Logging Tables

#### `log_config`
Logging configuration.
- `id` (PK)
- `guild_id` (BigInt, Unique)
- `log_channel_id` (BigInt)
- Event toggles (all Boolean, default=True unless noted):
  - `log_message_delete`, `log_message_edit`
  - `log_member_join`, `log_member_leave`, `log_member_update`
  - `log_voice_state` (default=False)
  - `log_channel_create`, `log_channel_delete` (default=False)
  - `log_role_create`, `log_role_delete` (default=False)
  - `log_ban`, `log_unban`, `log_moderation`
- `created_at`, `updated_at` (DateTime)

---

## Relationships

```
guild_settings
├── warnings (1:N)
└── (referenced by most tables via guild_id)

user_levels
└── level_rewards (N:M through level)

shop_items
└── inventory_items (purchased items)
```

## Indexes

Performance-optimized indexes on:
- `guild_id` (most tables)
- `user_id` (economy, levels, inventory, violations)
- `guild_id + user_id` (combined where applicable)

## JSON Data Fields

Several tables use JSON text fields for flexible data:
- `guild_settings.extra_settings` - Additional guild config
- `audit_log.details` - Action-specific data
- `automod_rules.data` - Word lists, regex patterns
- `tickets.transcript` - Message history
