import os
import django

def pytest_configure(config=None):
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
    try:
        django.setup()
        from django.core.management import call_command
        try:
            call_command('migrate', verbosity=0, interactive=False)
        except Exception:
            pass
    except Exception as e:
        import logging
        logging.getLogger(__name__).error(f"Django setup failed: {e}")
        raise
    if config:
        config.addinivalue_line("markers", "django_db: mark test to use django db")