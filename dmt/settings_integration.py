# flake8: noqa
from dmt.settings_shared import *

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'ci_test',
        'HOST': 'localhost',
        'PORT': '5432',
        'USER': 'postgres',
        'PASSWORD': 'postgres',  # nosec B105
        'ATOMIC_REQUESTS': True,
        }
    }
