from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.views.decorators.csrf import ensure_csrf_cookie
from django.contrib.auth.models import User
from .models import StudentProfile


def home(request):
	# show login form on home page
	error = None
	# preserve next parameter to redirect after login
	next_url = request.GET.get('next') or request.POST.get('next')
	if request.method == 'POST':
		username = request.POST.get('username')
		password = request.POST.get('password')
		user = authenticate(request, username=username, password=password)
		if user:
			login(request, user)
			# if a next param was provided, go there after login
			next_post = request.POST.get('next')
			if next_post:
				return redirect(next_post)
			if next_url:
				return redirect(next_url)
			return redirect('eventss:event_list')
		else:
			error = 'Invalid credentials'
	return render(request, 'index/home.html', {'error': error, 'next': next_url})


@ensure_csrf_cookie
def signup(request):
	# allow a next parameter so we can return the user to the page they came from
	next_url = request.GET.get('next') or request.POST.get('next')
	if request.method == 'POST':
		username = request.POST.get('username').strip()
		password = request.POST.get('password')
		full_name = request.POST.get('full_name', '').strip()
		college_id = request.POST.get('college_id', '').strip()
		department = request.POST.get('department', '').strip()
		year = request.POST.get('year', '').strip()
		phone_number = request.POST.get('phone_number', '').strip()

		if not username or not password:
			return render(request, 'index/signup.html', {'error': 'Provide username and password'})

		user = User.objects.create_user(username=username, password=password)
		user.first_name = full_name
		user.save()
		StudentProfile.objects.create(
			user=user,
			full_name=full_name,
			college_id=college_id,
			department=department,
			year=year,
			phone_number=phone_number,
		)
		# auto-login
		user = authenticate(request, username=username, password=password)
		if user:
			login(request, user)
			# if a next url was provided, return there
			if next_url:
				return redirect(next_url)
				return redirect('eventss:event_list')
	return render(request, 'index/signup.html', {'next': next_url})


def signout(request):
	logout(request)
	return redirect('index:home')
