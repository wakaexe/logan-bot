#!/bin/bash
# Discord Bot + Web Panel Launcher

echo "Discord Bot + Web Panel Launcher"
echo "================================="
echo ""
echo "1. Start Bot Only"
echo "2. Start Web Panel Only"
echo "3. Start Both"
echo "4. Initialize Database"
echo ""
read -p "Enter choice (1-4): " choice

case $choice in
    1)
        echo "Starting Bot..."
        python3 bot/main.py
        ;;
    2)
        echo "Starting Web Panel..."
        python3 -m web.app
        ;;
    3)
        echo "Starting both services..."
        python3 bot/main.py &
        BOT_PID=$!
        python3 -m web.app &
        WEB_PID=$!
        echo "Bot PID: $BOT_PID"
        echo "Web PID: $WEB_PID"
        echo "Press Ctrl+C to stop both"
        wait $BOT_PID $WEB_PID
        ;;
    4)
        echo "Initializing Database..."
        python3 -c "from shared.database import init_db; init_db()"
        echo "Database initialized!"
        ;;
    *)
        echo "Invalid choice"
        ;;
esac
