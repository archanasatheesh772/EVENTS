from django.contrib import admin
from .models import StudentProfile


@admin.register(StudentProfile)
class StudentProfileAdmin(admin.ModelAdmin):
	list_display = ('user', 'full_name', 'college_id', 'department', 'year')
	search_fields = ('user__username', 'full_name', 'college_id')
