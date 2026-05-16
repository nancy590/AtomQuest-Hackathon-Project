from django.shortcuts import render, redirect
from .models import Goal

def home(request):
    goals = Goal.objects.all()

    if request.method == 'POST':
        title = request.POST['title']
        description = request.POST['description']
        target = request.POST['target']
        weightage = request.POST['weightage']
        status = request.POST['status']

        Goal.objects.create(
            title=title,
            description=description,
            target=target,
            weightage=weightage,
            status=status
        )

        return redirect('/')

    return render(request, 'home.html', {'goals': goals})