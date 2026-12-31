from django.db import models
from accounts.models import CustomUser
# Create your models here.

class Category(models.Model):
    name = models.CharField(max_length=50)
    def __str__(self):
        return self.name


class Trainer(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE)
    specializetion = models.CharField(max_length=50)
    experience = models.CharField(max_length=50)
    description = models.TextField()
    salary = models.DecimalField(max_digits=15, decimal_places=2)
    is_active = models.BooleanField(default=True)


class PlanAbonement(models.Model):
    name = models.CharField(max_length=50)
    description = models.TextField()
    price = models.DecimalField(max_digits=15, decimal_places=2)
    duration_days = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=False)


class Abonement(models.Model):
    TYPE = [
        ("active", "Active"),
        ("procces", "Process"),
        ("cancelled", "Cancelled")
    ]
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    plan = models.ForeignKey(PlanAbonement, on_delete=models.CASCADE)
    trainer = models.ForeignKey(Trainer, on_delete=models.CASCADE)
    start_date = models.DateTimeField(auto_now_add=True)
    end_date = models.DateTimeField(auto_now_add=False)
    price = models.DecimalField(max_digits=15, decimal_places=2)
    status = models.CharField(max_length=50, choices=TYPE)
    created_at = models.DateTimeField(auto_now_add=True)


    
    