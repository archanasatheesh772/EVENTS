from django.db import models
from django.conf import settings


class StudentProfile(models.Model):
	user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
	full_name = models.CharField(max_length=200, blank=True)
	college_id = models.CharField(max_length=50, blank=True)
	department = models.CharField(max_length=200, blank=True)
	year = models.CharField(max_length=4, blank=True)
	phone_number = models.CharField(max_length=30, blank=True)

	def __str__(self):
		return self.full_name or self.user.username
