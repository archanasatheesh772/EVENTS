from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse
from .models import Event, Registration


def event_list(request):
	category = request.GET.get('category')
	events = Event.objects.all()
	if category:
		events = events.filter(category=category)
	categories = Event.CATEGORY_CHOICES
	return render(request, 'eventss/event_list.html', {'events': events, 'categories': categories, 'selected': category})


def event_detail(request, pk):
	event = get_object_or_404(Event, pk=pk)
	return render(request, 'eventss/event_detail.html', {'event': event})


def register(request, pk):
	event = get_object_or_404(Event, pk=pk)
	if request.method == 'POST':
		full_name = request.POST.get('full_name', '').strip()
		email = request.POST.get('email', '').strip()
		college_id = request.POST.get('college_id', '').strip()
		department = request.POST.get('department', '').strip()
		year = request.POST.get('year', '').strip()
		phone_number = request.POST.get('phone_number', '').strip()

		if not (full_name and email):
			error = 'Please provide name and email.'
			return render(request, 'eventss/event_detail.html', {'event': event, 'error': error})

		# check registration window
		from django.utils import timezone
		now = timezone.now()
		if event.last_registration_date and now > event.last_registration_date:
			error = 'Registration for this event is closed.'
			return render(request, 'eventss/event_detail.html', {'event': event, 'error': error})

		# check capacity
		if event.max_participants:
			total_regs = event.registrations.count()
			if total_regs >= event.max_participants:
				error = 'Event is full.'
				return render(request, 'eventss/event_detail.html', {'event': event, 'error': error})

		reg = Registration.objects.create(
			user=request.user if request.user.is_authenticated else None,
			event=event,
			full_name=full_name,
			email=email,
			college_id=college_id,
			department=department,
			year=year,
			phone_number=phone_number,
			status='PENDING',
		)

		return redirect(reverse('eventss:registration_success', args=[event.pk]))

	return render(request, 'eventss/event_detail.html', {'event': event})


def registration_success(request, pk):
	event = get_object_or_404(Event, pk=pk)
	return render(request, 'eventss/registration_success.html', {'event': event})
