from django.db import models


class Video(models.Model):
    youtube_url = models.URLField(
        verbose_name="YouTube ссылка"
    )
    description = models.TextField(
        verbose_name="Описание",
        blank=True,
        null=True
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Дата создания"
    )

    def __str__(self):
        return f"Video - {self.youtube_url}"