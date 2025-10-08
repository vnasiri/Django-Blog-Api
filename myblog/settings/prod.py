from .common import *
import os


DEBUG = os.environ.get('DEBUG')

SECRET_KEY = os.environ.get('SECRET_KEY')

ALLOWED_HOSTS = os.environ.get('ALLOWED_HOSTS', '127.0.0.1').split(',')

# Deployment settings
# Protecting against XSS attacks
# SECURE_BROWSER_XSS_FILTER = True
# SECURE_CONTENT_TYPE_NOSNIFF = True

# CSRF Protection
# SESSION_COOKIE_SECURE = True
# CSRF_COOKIE_SECURE = True

# SSL redirect
# SECURE_SSL_REDIRECT = True

# Enable HSTS
# SECURE_HSTS_SECONDS = 86400
# SECURE_HSTS_PRELOAD = True
# SECURE_HSTS_INCLUDE_SUBDOMAINS = True

# CSP (Content Security policy)
# ...