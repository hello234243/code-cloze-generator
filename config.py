"""Конфигурация приложения.

Параметры считываются из переменных окружения, что позволяет менять настройки
без правки кода (12-factor app). Значения по умолчанию рассчитаны на локальный
запуск разработчиком.
"""
import os


class Config:
    """Базовая конфигурация."""

    # Ключ для подписи сессий Flask. В продакшене ОБЯЗАТЕЛЬНО переопределить.
    SECRET_KEY = os.environ.get("SECRET_KEY", "dev-secret-change-me")

    # Строка подключения к БД. По умолчанию — локальный файл SQLite; в продакшене
    # рекомендуется PostgreSQL, например:
    #   postgresql+psycopg2://user:password@localhost:5432/cloze
    SQLALCHEMY_DATABASE_URI = os.environ.get(
        "DATABASE_URL", "sqlite:///cloze.db"
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Параметры генерации заданий.
    MIN_TASKS = 3
    MAX_TASKS = 30
    MAX_FRAGMENT_LINES = 15


class DevelopmentConfig(Config):
    DEBUG = True


class ProductionConfig(Config):
    DEBUG = False


config_by_name = {
    "development": DevelopmentConfig,
    "production": ProductionConfig,
    "default": DevelopmentConfig,
}
