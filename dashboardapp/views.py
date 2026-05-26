from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from myapp.models import Course, Instructor


def login_view(request):

    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            messages.success(request, f'Welcome back, {username}!')
            return redirect('home')
        else:
            messages.error(request, 'Invalid username or password.')

    return render(request, 'login.html')


def home(request):
    courses = Course.objects.all()[:5]
    instructors = Instructor.objects.all()[:5]
    course_count = Course.objects.count()
    instructor_count = Instructor.objects.count()
    return render(request, 'home.html', {
        'courses': courses,
        'instructors': instructors,
        'course_count': course_count,
        'instructor_count': instructor_count,
        'user': request.user,
    })


def register(request):

    error = None

    if request.method == 'POST':

        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')

        if not username or not password:
            error = 'Username and password are required.'
            messages.error(request, error)
        elif User.objects.filter(username=username).exists():
            error = 'That username is already taken.'
            messages.error(request, error)
        else:
            User.objects.create_user(
                username=username,
                email=email,
                password=password
            )
            messages.success(request, 'Registration successful! You can now log in.')
            return redirect('login')

    return render(request, 'register.html', {'error': error})


def forgot_password(request):

    if request.method == 'POST':

        email = request.POST.get('email')

        messages.success(
            request,
            f'Password reset link has been sent to {email}'
        )

    return render(request, 'forgot_password.html')


def logout_view(request):
    logout(request)
    messages.success(request, 'You have been logged out successfully.')
    return redirect('login')