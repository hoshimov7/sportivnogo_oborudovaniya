from django.db import models
from django.utils import timezone
# Create your models here.

class Users(models.Model):
    id_user = models.CharField(max_length=25, unique=True)
    name = models.CharField(max_length=100)
    surname = models.CharField(max_length=100)
    last_name =  models.CharField(max_length=100, blank=True, null=True)
    phone = models.CharField(max_length=20)
    address = models.CharField(max_length=20)
    pasport_number = models.CharField(max_length=30, unique=True)
    description = models.TextField(null=True, blank=True)
    def __self__(self):
        return f"Name: {self.name} phone: {self.phone} "

class Warehouse(models.Model):
    code_obo = models.CharField(max_length=50)
    name =  models.CharField(max_length=50)
    count = models.PositiveIntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    ostatok = models.CharField(max_length=30)

    def __str__(self):
        return f"Name: {self.name} | price: {self.price}"

class Prokat(models.Model):
    user = models.ForeignKey(Users, on_delete=models.PROTECT, related_name='prokat')
    oborudovaniya = models.ForeignKey(Warehouse, on_delete=models.PROTECT)
    data_vidacha = models.DateTimeField(default=timezone.now)
    srok_vozvrat = models.DateTimeField()
    return_mark = models.BooleanField(default=False)
    oplata_prokat = models.BooleanField(default=False)

    def __str__(self):
        oplata = "Оплачена" if self.oplata_prokat == True else "Неоплачена"
        return f"User: {self.user} | Оборудования: {self.oborudovaniya} | Оплата Пркат {oplata}"
