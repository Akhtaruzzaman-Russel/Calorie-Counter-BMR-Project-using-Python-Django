from django.db import models

from django.contrib.auth.models import User

# Create your models here.


class UserProfileModel(models.Model):
    GENDERS=[
        ('Male', 'Male'),
        ('Female', 'Female'),
    ]
    users=models.OneToOneField(User, on_delete=models.CASCADE, null=True, related_name='user_profile')
    name=models.CharField(max_length=100, null=True)
    age=models.PositiveIntegerField(null=True)
    gender=models.CharField(choices=GENDERS, max_length=20, null=True)
    weight=models.FloatField(null=True)
    height=models.FloatField(null=True)

    def __str__(self):
        return f'{self.name}-{self.age}'
    

class DailyConsumedCalorieModel(models.Model):
    users=models.ForeignKey(User, on_delete=models.CASCADE, null=True, related_name='user_daily_consumed_calorie')
    items_name=models.CharField(max_length=100, null=True)
    calories=models.FloatField(null=True)
    date=models.DateField(null=True)


    def __str__(self):
        return f'{self.users.username}-{self.items_name}'


class TotalConsumedModel(models.Model):
    users=models.ForeignKey(User, on_delete=models.CASCADE, null=True, related_name='user_total_consumed')
    total_calories=models.FloatField(null=True)
    date=models.DateField(null=True)

    def __str__(self):
        return f'{self.users.username}-{self.total_calories}'



