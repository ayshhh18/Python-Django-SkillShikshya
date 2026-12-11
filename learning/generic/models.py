from django.db import models
from base.models import BaseModel
from django.conf import settings


class Customer(BaseModel):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True, null=True)


    def __str__(self):
        return self.name


class Order(BaseModel):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name='orders')
    order_date = models.DateTimeField(auto_now_add=True)
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)


    def __str__(self):
        return f"Order {self.pk} - {self.customer.name}"



class Doctor(BaseModel):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='doctor_profile',null=True,blank=True)
    name = models.CharField(max_length=100)
    specialization = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True, null=True)


    def __str__(self):
        return self.name


class Patient(BaseModel):
    name = models.CharField(max_length=100)
    age = models.PositiveIntegerField()
    gender = models.CharField(max_length=10)
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True, null=True)
    doctor = models.ForeignKey(Doctor, on_delete=models.SET_NULL, null=True, blank=True, related_name='patients')


    def __str__(self):
        return self.name

class Book(models.Model):
    title = models.CharField(max_length=150)
    pages = models.PositiveIntegerField()
    genre = models.CharField(max_length=50, blank=True, default='')
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    author = models.ForeignKey(
        'base.Author', on_delete=models.SET_NULL, null=True, blank=True, related_name='books'
    )

    def __str__(self):
        return self.title
