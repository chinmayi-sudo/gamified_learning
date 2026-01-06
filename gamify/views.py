from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages

def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, 'Invalid username or password')
    return render(request, 'gamify/login.html')


def logout_view(request):
    logout(request)
    return redirect('login')


@login_required
def dashboard(request):
    context = {
        'lessons_completed': 5,
        'tokens': 120,
        'streak_days': 7,
        'recent_activities': [
            "Completed Lesson 1: HTML Basics ✅",
            "Earned 20 Sharp Tokens 🎉",
            "Completed Quiz 2: CSS Fundamentals ✅"
        ]
    }
    return render(request, 'gamify/dashboard.html', context)


@login_required
def leaderboard(request):
    leaderboard_data = [
        {'username': 'Alice', 'tokens': 250},
        {'username': 'Bob', 'tokens': 200},
        {'username': 'Charlie', 'tokens': 180},
        {'username': 'David', 'tokens': 150},
    ]
    context = {'leaderboard': leaderboard_data}
    return render(request, 'gamify/leaderboard.html', context)

