from .base import *

THIRD_PARTY_APPS = ["debug_toolbar"]

DEBUG = config("DEBUG", default=True, cast=bool)

if DEBUG:
    INSTALLED_APPS += THIRD_PARTY_APPS

THIRD_PARTY_MIDDLEWARE = ["debug_toolbar.middleware.DebugToolbarMiddleware"]

if DEBUG:
    MIDDLEWARE += THIRD_PARTY_MIDDLEWARE

# Database
# https://docs.djangoproject.com/en/4.0/ref/settings/#databases
# DATABASES = {
#     "default": {
#     "ENGINE": "django.db.backends.postgresql_psycopg2",
#     "NAME": config("SQL_DATABASE"),
#     "USER": config("SQL_USER"),
#     "PASSWORD": config("SQL_PASSWORD"),
#     "HOST": config("SQL_HOST"),
#     "PORT": config("SQL_PORT"),
#     "ATOMIC_REQUESTS": True,
#     }
# }
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

INTERNAL_IPS = [
    "127.0.0.1",
]

if config('SQL_HOST', default=''):
    DATABASES = {'default': {'ENGINE': 'django.db.backends.postgresql', 'NAME': config('SQL_DATABASE'), 'USER': config('SQL_USER'), 'PASSWORD': config('SQL_PASSWORD'), 'HOST': config('SQL_HOST'), 'PORT': config('SQL_PORT', default='5432')}}
