from django.db import models
from django.core.validators import MinLengthValidator, MinValueValidator, MaxValueValidator
from Event.validators import data_validator_date

class Event(models.Model):
    title = models.CharField(max_length=100, validators=[MinLengthValidator(5)])
    capacity = models.PositiveIntegerField(validators=[MinValueValidator(1), MaxValueValidator(500)])
    date = models.DateTimeField(validators=[data_validator_date])
    is_online = models.BooleanField('online', default=False)
    link = models.URLField(blank=True, null=True)

    def __str__(self):
        return self.name
