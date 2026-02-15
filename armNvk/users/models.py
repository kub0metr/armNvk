from django.db import models


# Create your models here.
class User(models.Model):
    telegram_id = models.CharField(unique=True)
    telegram_username = models.CharField()
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        if self.first_name:
            return f"{self.first_name} {self.telegram_username}"

    class Meta:
        verbose_name_plural="Пользователи"
        verbose_name = "Пользователь"
