"""Точка входа для локального запуска сервиса.

Запуск:
    python run.py

Сервер поднимется на http://127.0.0.1:5000
"""
import os

from app import create_app

app = create_app(os.environ.get("FLASK_CONFIG", "default"))

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
