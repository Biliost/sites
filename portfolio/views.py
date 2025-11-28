from django.shortcuts import render
from django.http import HttpResponse


def portfolio_views(request):
    return HttpResponse('Page principael de mon portfolio')

def contact(request):
    return render(request, 'portfolio/contact.html')
    #return HttpResponse('page de contact')