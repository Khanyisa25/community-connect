from django.shortcuts import render

def confirmation(request):
    # This is just a fallback - we're actually using the view from pages
    return render(request, 'reports/confirmation.html', {
        'reference': 'FXL-UNKNOWN'
    })