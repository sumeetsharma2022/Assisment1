from django.test import TestCase
from django.conf import settings


class EnvironmentConfigTest(TestCase):
    def test_database_config(self):
        """Test that database configuration is properly set from environment variables."""
        self.assertEqual(settings.DATABASES['default']['ENGINE'], 'django.db.backends.postgresql')
        self.assertEqual(settings.DATABASES['default']['HOST'], 'db')
        self.assertEqual(settings.DATABASES['default']['PORT'], '5432')

    def test_debug_setting(self):
        """Test that DEBUG setting is properly set from environment variables."""
        self.assertTrue(settings.DEBUG)  # Should be True as we set DEBUG=1 in .env