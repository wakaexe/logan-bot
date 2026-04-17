@echo off
chcp 65001 >nul
echo ==========================================
echo ЗАГРУЗКА НА GITHUB
echo ==========================================
echo.

:: Проверка git
git --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Git не установлен!
    echo Скачай с: https://git-scm.com/download/win
    echo Установи и перезапусти
    pause
    exit
)

echo ✅ Git найден
echo.

:: Инициализация
echo [1/5] Инициализация репозитория...
git init
git branch -M main

echo.
echo [2/5] Добавление файлов...
git add .

echo.
echo [3/5] Создание коммита...
git commit -m "Initial commit"

echo.
echo [4/5] Подключение к GitHub...

set /p username="Введи свой ник на GitHub: "

git remote add origin https://github.com/%username%/Logan.git

echo.
echo [5/5] Отправка на GitHub...
git push -u origin main

echo.
echo ==========================================
if %errorlevel% == 0 (
    echo ✅ УСПЕХ! Файлы загружены на GitHub
    echo Ссылка: https://github.com/%username%/Logan
) else (
    echo ❌ ОШИБКА. Попробуй еще раз.
    echo Возможно нужно создать репозиторий "Logan" на сайте github.com
)
echo ==========================================
pause
