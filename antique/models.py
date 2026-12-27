from django.db import models
from django.contrib.auth.models import User
from simple_history.models import HistoricalRecords

class Era(models.Model):
    name = models.CharField(max_length=100, verbose_name="Эпоха")

    class Meta:
        verbose_name = "Эпоха"
        verbose_name_plural = "Эпохи"
        ordering = ['name']

    def __str__(self):
        return self.name


class Item(models.Model):
    title = models.CharField(max_length=200, verbose_name="Название предмета")
    era = models.ForeignKey(Era, on_delete=models.CASCADE, related_name='items', verbose_name="Эпоха")
    min_offer = models.DecimalField(max_digits=12, decimal_places=2, verbose_name="Минимальная цена")
    certified = models.BooleanField(default=False, verbose_name="Сертифицирован")
    year = models.IntegerField(verbose_name="Год создания")
    sold = models.BooleanField(default=False, verbose_name="Продан")
    history = HistoricalRecords()

    class Meta:
        verbose_name = "Предмет"
        verbose_name_plural = "Предметы"
        ordering = ['title', 'id']

    def __str__(self):
        return f"{self.title} ({self.year})"


class Offer(models.Model):
    item = models.ForeignKey(Item, on_delete=models.CASCADE, related_name='offers', verbose_name="Предмет")
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='offers', verbose_name="Владелец")
    amount = models.DecimalField(max_digits=12, decimal_places=2, verbose_name="Сумма предложения")

    class Meta:
        verbose_name = "Ценовое предложение"
        verbose_name_plural = "Ценовые предложения"
        ordering = ['-id']

    def __str__(self):
        return f"{self.owner.username}: {self.amount} за {self.item.title}"