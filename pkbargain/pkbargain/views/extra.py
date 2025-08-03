from django.shortcuts import render

def privacy(request):
    return render(request, 'privacy.html')

def blogs(request):
    return render(request, 'blogs.html')
