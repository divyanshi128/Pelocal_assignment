"""
Django settings for pelocalTodo project.

Small improvements:
 - read SECRET_KEY and DEBUG from environment (use .env in dev)
 - explicit DB_PATH and comment where tasks table is stored
 - STATICFILES_DIRS pointed to todo/static
 - TIME_ZONE set to Asia/Kolkata for local dev (change if needed)
"""

from pathlib import Path
import os
from dotenv import load_dotenv

# load .env (optional; create a .env file with SECRET_KEY, DEBUG, DB_PATH if you want)
load_dotenv()

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent

# DB_PATH is where our raw-sql todo table will be created by todo/db.py
# Default: <project-root>/todo.db
DB_PATH = os.getenv("DB_PATH", str(BASE_DIR / "todo.db"))

# SECURITY
SECRET_KEY = os.getenv("SECRET_KEY", "unsafe-local-secret-do-not-use-in-prod")
DEBUG = os.getenv("DEBUG", "True").lower() in ("1", "true", "yes")

# For dev: include localhost and 127.0.0.1; update for deployment
ALLOWED_HOSTS = os.getenv("ALLOWED_HOSTS", "localhost,127.0.0.1").split(",")

# Application definition
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'todo',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'pelocalTodo.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / "todo" / "templates"],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'pelocalTodo.wsgi.application'

# Django migrations DB (Django's tables, admin/auth/etc.)
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# Timezone — developer note said Asia/Kolkata
LANGUAGE_CODE = 'en-us'
TIME_ZONE = os.getenv("TIME_ZONE", "Asia/Kolkata")
USE_I18N = True
USE_TZ = True

# Static files (JS/CSS)
STATIC_URL = 'static/'
# Ensure Django serves your app static files during development
STATICFILES_DIRS = [BASE_DIR / "todo" / "static"]

# Default primary key field type
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# CSRF / security (optional: add when testing cross-origin)
# CSRF_TRUSTED_ORIGINS = os.getenv("CSRF_TRUSTED_ORIGINS", "http://localhost").split(",")

# Logging (simple console)
LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "handlers": { "console": {"class": "logging.StreamHandler"}, },
    "root": { "handlers": ["console"], "level": "INFO", },
}
