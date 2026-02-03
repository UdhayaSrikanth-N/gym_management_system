from django.db import models
from datetime import date

class Member(models.Model):
    member_id = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=100)
    photo = models.ImageField(upload_to='members/', null=True, blank=True)
    start_date = models.DateField()
    end_date = models.DateField()
    total_workout_hours = models.FloatField(default=0)

    def remaining_days(self):
        days = (self.end_date - date.today()).days
        return max(days, 0)

    def __str__(self):
        return self.name


class Attendance(models.Model):
    member = models.ForeignKey(Member, on_delete=models.CASCADE)
    date = models.DateField(auto_now_add=True)
    check_in = models.DateTimeField(null=True, blank=True)
    check_out = models.DateTimeField(null=True, blank=True)

    def workout_hours(self):
        if self.check_in and self.check_out:
            diff = self.check_out - self.check_in
            return diff.total_seconds() / 3600
        return 0    


class Trainer(models.Model):
    name = models.CharField(max_length=100)
    photo = models.ImageField(upload_to='trainers/', null=True, blank=True)
    speciality = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Equipment(models.Model):
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='equipment/',null=True,blank=True)
    quantity = models.PositiveIntegerField(default=1)

    def __str__(self):
        return self.name


class Supplement(models.Model):
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='supplements/',null=True,blank=True)
    old_price = models.FloatField()
    new_price = models.FloatField()

    def __str__(self):
        return self.name
