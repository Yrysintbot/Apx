from django.db import models


class Note(models.Model):
    title = models.CharField(
        max_length=255,
        verbose_name="название заметки",
        help_text="короткое название заметки (до 255 символов)"
    )
    text = models.TextField(
        verbose_name="текст заметки",
        help_text="основной текст заметки"
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="дата создания",
        help_text="время, когда заметка была создана"
    )

    def str(self):
        return f"{self.title} ---> {self.created_at}"