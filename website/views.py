from django.shortcuts import render
from .models import Project, Contact

def home(request):

    if request.method == "POST":
        Contact.objects.create(
            name=request.POST.get("name"),
            email=request.POST.get("email"),
            message=request.POST.get("message")
        )

    projects = Project.objects.all()

    return render(request, 'home.html', {
        'projects': projects
    })