from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from eventss.models import Event, Registration
from django.db.models import Count


@login_required
def student_dashboard(request):
	user = request.user
	my_regs = Registration.objects.filter(user=user)
	upcoming = Event.objects.order_by('date')[:5]
	return render(request, 'core/student_dashboard.html', {'my_regs': my_regs, 'upcoming': upcoming})


@login_required
def admin_dashboard(request):
	if not request.user.is_staff:
		return redirect('index:home')
	total_events = Event.objects.count()
	total_participants = Registration.objects.count()
	per_event = Event.objects.annotate(reg_count=Count('registrations')).order_by('-reg_count')
	return render(request, 'core/admin_dashboard.html', {'total_events': total_events, 'total_participants': total_participants, 'per_event': per_event})
