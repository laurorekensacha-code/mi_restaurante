from django.apps import AppConfig

class RestoAppConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'resto_app'

    def ready(self):
      import resto_app.signals 