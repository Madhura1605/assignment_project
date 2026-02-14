from django.shortcuts import render, redirect
from .models import Assignment

def home(request):
    # Store username in session
    if request.method == "POST" and "set_name" in request.POST:
        request.session['username'] = request.POST.get('username')
        return redirect('home')

    # Submit assignment
    if request.method == "POST" and "submit_assignment" in request.POST:
        Assignment.objects.create(
            student_name=request.session.get('username'),
            title=request.POST.get('title'),
            description=request.POST.get('description'),
            document=request.FILES.get('document')
        )
        return redirect('home')

    assignments = Assignment.objects.all()
    username = request.session.get('username')

    return render(request, "home.html", {
        "assignments": assignments,
        "username": username
    })
