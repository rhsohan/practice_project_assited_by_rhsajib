
from django.http import HttpResponse
from django.shortcuts import render
from django.http import Http404
from . import db

def demo_index(request):
    return HttpResponse("Hello Sohan!")

def index(request):
    return render (request, 'app1/index.html')

def cities_info(request):
    cities_number= len(db.cities)
    return HttpResponse(f"total number of cities in database is {cities_number}.")

def city_list(request):
    """Show all cities with hyperlinks"""
    return render(request, 'app1/city_list.html', {
        "cities": db.cities
    })

def city_detail(request, city_name):
    """Show details of one city"""
    city_info = db.cities.get(city_name.lower())   # match lowercase key
    if not city_info:
        raise Http404("City not found")
    return render(request, 'app1/city_detail.html', {
        "city_name": city_name.capitalize(),
        "city_info": city_info
    })

