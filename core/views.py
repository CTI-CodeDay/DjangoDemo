from django.shortcuts import render

def home(request):
    context = {
        'name': 'CodeDay Labs'
    }
    return render(request, 'core/home.html', context)
