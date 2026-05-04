from django.db import models
from django.conf import settings


class Event(models.Model):
	CATEGORY_CHOICES = [
		('TECH', 'Technical'),
		('CULT', 'Cultural'),
		('SPORT', 'Sports'),
		('WORK', 'Workshop'),
		('SEM', 'Seminar'),
	]

	title = models.CharField(max_length=200)
	description = models.TextField(blank=True)
	date = models.DateTimeField()
	location = models.CharField(max_length=200, blank=True)
	image = models.ImageField(upload_to='events/', null=True, blank=True)
	category = models.CharField(max_length=10, choices=CATEGORY_CHOICES, default='TECH')
	last_registration_date = models.DateTimeField(null=True, blank=True)
	max_participants = models.PositiveIntegerField(null=True, blank=True)
	organizer_name = models.CharField(max_length=200, blank=True)
	contact_email = models.EmailField(blank=True)
	contact_phone = models.CharField(max_length=30, blank=True)
	winners = models.TextField(blank=True, help_text='Comma separated winners or notes')

	class Meta:
		ordering = ['date']

	def __str__(self):
		return f"{self.title} ({self.date.date()})"


class Registration(models.Model):
	YEAR_CHOICES = [
		('1', '1st'),
		('2', '2nd'),
		('3', '3rd'),
		('4', '4th'),
	]

	STATUS_CHOICES = [
		('PENDING', 'Pending'),
		('APPROVED', 'Approved'),
		('REJECTED', 'Rejected'),
	]

	user = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.SET_NULL)
	event = models.ForeignKey(Event, on_delete=models.CASCADE, related_name='registrations')
	full_name = models.CharField(max_length=200)
	email = models.EmailField()
	college_id = models.CharField(max_length=50, blank=True)
	department = models.CharField(max_length=200, blank=True)
	year = models.CharField(max_length=2, choices=YEAR_CHOICES, blank=True)
	phone_number = models.CharField(max_length=30, blank=True)
	status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='PENDING')
	certificate = models.FileField(upload_to='certificates/', null=True, blank=True)
	created_at = models.DateTimeField(auto_now_add=True)

	def __str__(self):
		return f"{self.full_name} -> {self.event.title}"
