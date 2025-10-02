
from django.urls import path
from . import views

app_name = 'app1'
urlpatterns = [ 
    path('demo_index/', views.demo_index, name='demo_index'),
    path('index/', views.index, name='index'),
    path('cities/', views.city_list, name='city_list'),           # list of all cities
    path('cities/<str:city_name>/', views.city_detail, name='city_detail'),  # city details
] 
