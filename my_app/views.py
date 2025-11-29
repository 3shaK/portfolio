from django.shortcuts import render

def home(request):
    return render(request, 'my_app/index.html')

def about(request):
    return render(request, 'my_app/about.html')

def contact(request):
    return render(request, 'my_app/contact.html')

def projects(request):
    return render(request, 'my_app/projects.html')

