from .base import *


ALLOWED_HOSTS = os.getenv('ALLOWED_HOSTS', '').split(',')


# override database for production

# DATABASES = {
#     'default': {
#         'ENGINE': 'django.db.backends.sqlite3',
#         'NAME': BASE_DIR / 'db.sqlite3',
#     }
# }