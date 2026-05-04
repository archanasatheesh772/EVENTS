from django.contrib import admin
from .models import Event, Registration


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
	list_display = ('title', 'date', 'location', 'max_participants', 'category')
	search_fields = ('title', 'description', 'organizer_name')


@admin.register(Registration)
class RegistrationAdmin(admin.ModelAdmin):
	list_display = ('full_name', 'email', 'event', 'created_at')
	list_filter = ('event',)
	search_fields = ('full_name', 'email', 'college_id')
