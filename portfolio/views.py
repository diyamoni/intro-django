
from django.shortcuts import render, get_object_or_404
from .models import Project

def home(request):
    return render(request, 'home.html')

def project_list(request):  # projects না, project_list
    projects = Project.objects.all()
    return render(request, 'project_list.html', {'projects': projects})

def project_detail(request, pk):
    project = get_object_or_404(Project, pk=pk)
    return render(request, 'project_detail.html', {'project': project})

def about(request):
    return render(request, 'about.html')