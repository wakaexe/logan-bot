# Discord Bot Commands Reference

## 🛡️ Moderation

| Command | Description | Permission |
|---------|-------------|------------|
| `/warn @user [reason]` | Warn a user | Moderate Members |
| `/warnings [@user]` | View user warnings | Moderate Members |
| `/clear <amount> [@user]` | Delete messages | Manage Messages |
| `/kick @user [reason]` | Kick user | Kick Members |
| `/ban @user [reason] [delete_days]` | Ban user | Ban Members |
| `/unban <user_id> [reason]` | Unban user by ID | Ban Members |
| `/timeout @user <duration> [reason]` | Timeout user (1m, 1h, 1d) | Moderate Members |
| `/lock [#channel] [reason]` | Lock channel | Manage Channels |
| `/unlock [#channel]` | Unlock channel | Manage Channels |
| `/slowmode <seconds> [#channel]` | Set slowmode | Manage Channels |

## 💰 Economy

| Command | Description | Cooldown |
|---------|-------------|----------|
| `/balance [@user]` | Check balance | - |
| `/daily` | Claim daily reward (100 coins) | 24 hours |
| `/work` | Work for coins (10-50 coins) | 2 minutes |
| `/give @user <amount>` | Give coins to user | - |
| `/deposit <amount\|all>` | Deposit to bank | - |
| `/withdraw <amount\|all>` | Withdraw from bank | - |
| `/shop` | View shop items | - |
| `/buy <item_id> [quantity]` | Purchase item | - |
| `/inventory` | View your items | - |
| `/leaderboard [type] [limit]` | Richest users (wallet/bank/total) | - |

## 📈 Levels

| Command | Description | Permission |
|---------|-------------|------------|
| `/rank [@user]` | View rank card | - |
| `/leaderboard` | View XP leaderboard | - |
| `/setlevel @user <level>` | Set user level | Administrator |
| `/addrankreward <level> @role` | Add role reward | Administrator |
| `/removerankreward <level> @role` | Remove role reward | Administrator |

**XP System:**
- 15-25 XP per message (30s cooldown)
- Level up formula: `100 * (level^2)` XP needed

## 🎮 Games

| Command | Description |
|---------|-------------|
| `/8ball <question>` | Ask the magic 8-ball |
| `/coinflip [heads\|tails]` | Flip a coin |
| `/dice [sides] [count]` | Roll dice (default: 1d6) |
| `/rps <rock\|paper\|scissors>` | Rock Paper Scissors |
| `/trivia` | Answer a trivia question (buttons) |
| `/slots [bet]` | Play slot machine |

## 🔧 Utilities

| Command | Description |
|---------|-------------|
| `/userinfo [@user]` | User information with roles |
| `/serverinfo` | Server statistics |
| `/avatar [@user] [server]` | Show user avatar |
| `/poll <question> <opt1> <opt2> [opt3] [opt4]` | Create poll with reactions |
| `/remind <time> <message>` | Set reminder (1m, 1h, 1d or HH:MM) |
| `/ping` | Bot latency check |

## 📝 Tickets

| Command | Description | Permission |
|---------|-------------|------------|
| `/ticketpanel` | Send ticket creation panel | Administrator |
| `/addtoticket @user` | Add user to ticket | Ticket Creator/Admin |
| `/removefromticket @user` | Remove user from ticket | Ticket Creator/Admin |

## 🤖 AutoMod

| Command | Description | Permission |
|---------|-------------|------------|
| `/automod <rule> <enabled> <action> [threshold]` | Configure automod | Administrator |
| `/addbadword <word>` | Add banned word | Administrator |
| `/removebadword <word>` | Remove banned word | Administrator |

**Rules:** banned_words, spam, caps, invites, links
**Actions:** delete, warn, mute, kick

## 👋 Welcome

| Command | Description | Permission |
|---------|-------------|------------|
| `/welcome [enabled] [#channel] [message]` | Configure welcome | Administrator |
| `/goodbye [enabled] [#channel] [message]` | Configure goodbye | Administrator |
| `/autorole [@role]` | Set auto-role (or disable) | Administrator |

**Placeholders:** `{user}`, `{username}`, `{server}`, `{membercount}`

## 📋 Logging

| Command | Description | Permission |
|---------|-------------|------------|
| `/setlogchannel #channel` | Set log channel | Administrator |
| `/togglelog <event>` | Toggle specific events | Administrator |

**Events:** message_delete, message_edit, member_join, member_leave, member_update, voice_state, channel_create, channel_delete, role_create, role_delete, ban, unban

## ⚙️ Settings

| Command | Description | Permission |
|---------|-------------|------------|
| `/set-greeting #channel [message]` | Set welcome | Admin/Manage Guild |
| `/set-modlog #channel` | Set mod log | Admin/Manage Guild |
| `/settings` | View settings | Admin/Manage Guild |

---

## Prefix Commands

All slash commands are also available with `!` prefix:
- `!warn @user reason`
- `!balance @user`
- `!rank @user`
- etc.

Note: Slash commands are recommended for better UX and permissions.
