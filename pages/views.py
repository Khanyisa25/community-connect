from django.shortcuts import render
from django.http import HttpResponseRedirect
from django.urls import reverse
import datetime

def home(request):
    # Check if the user submitted the form (POST request)
    if request.method == 'POST':
        # Get data from the form
        category = request.POST.get('category')
        location = request.POST.get('location')
        description = request.POST.get('description')
        name = request.POST.get('name')
        phone = request.POST.get('phone')
        
        # Generate a fake reference number using current date and time
        now = datetime.datetime.now()
        reference = f"FXL-{now.strftime('%Y%m%d')}-{now.strftime('%H%M%S')}"
        
        # Send user to confirmation page with the reference number
        return render(request, 'reports/confirmation.html', {
            'reference': reference,
            'category': category,
            'location': location,
        })
    
    # If it's not a POST request, just show the form
    return render(request, 'pages/home.html')


def about(request):
    return render(request, 'pages/about.html')


def help(request):
    return render(request, 'pages/help.html')
