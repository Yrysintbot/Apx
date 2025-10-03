from django.db import models


class Contact(models.Model):
    name = models.CharField(
        max_length=255,
        verbose_name="Имя контакта"
    )
    phone_number = models.CharField(
        max_length=20,
        verbose_name="Номер телефона"
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Дата создания"
    )

    def __str__(self):
        return self.name