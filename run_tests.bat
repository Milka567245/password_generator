@echo off
chcp 65001
echo Запуск тестов...
python -m unittest test_password_generator.py -v
echo.
pause