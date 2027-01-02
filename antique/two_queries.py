from django.db.models import Q
from .models import Item

# 8) Сложные запросы с Q (для оценки «4»)
# 1) Сертифицированные или доступные по цене предметы эпохи, кроме проданных.
# 2) Предметы до 1900 года или недорогие предметы выбранной эпохи, кроме предметов без сертификата.

# 1)
def certif_or_not_sold(era_id):
    return Item.objects.filter(
        (Q(certified=True) | Q(min_offer__lte=20000))
        & Q(era_id=era_id)
        & ~Q(sold=True)
    )

# 2)
def old_or_not_expens(era_id):
    return Item.objects.filter(
        (Q(year__lt=1900) | (Q(era_id=era_id) & Q(min_offer__lte=20000)))
        & ~Q(certified=False)
    )