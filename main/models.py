from django.db import models
import uuid

# Create your models here.

class Activity(models.Model):
    station = models.CharField(max_length=100)
    section = models.CharField(max_length=100)
    type = models.CharField(max_length=100)
    start_date = models.DateField()
    end_date = models.DateField(blank=True, null=True)
    special_dates = models.TextField(blank=True, null=True)  # Stores pretty or comma-separated dates
    remarks = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    unique_code = models.CharField(max_length=12, unique=True, blank=True, null=True)

    def __str__(self):
        if self.special_dates:
            return f"{self.station} - {self.section} - {self.type} (Special: {self.special_dates})"
        return f"{self.station} - {self.section} - {self.type} ({self.start_date})"


class Appointment(models.Model):
    activity_name = models.TextField(blank=True)
    section = models.TextField(blank=True)
    start_date = models.DateField()
    end_date =  models.DateField()
    special_dates = models.TextField(blank=True)
    title = models.TextField(blank=True)
    venue = models.TextField(blank=True)
    vprsd_personnel = models.TextField(blank=True)
    client = models.TextField(blank=True)
    num_female = models.TextField(blank=True)
    
    num_male = models.TextField(blank=True)
    station = models.TextField(blank=True)
    unique_code  = models.TextField(blank=True)


class Photos(models.Model):
    appointment = models.ForeignKey(Appointment, on_delete = models.CASCADE)
    remarks = models.TextField(blank=True)
    image_dir = models.ImageField(upload_to='media/', blank=True, null=True)