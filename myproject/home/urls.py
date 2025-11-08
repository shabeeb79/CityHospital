from django.urls import path,include
from . import views
urlpatterns = [
    path('', views.index,name="home"),
    path('about/', views.about ,name='about'),
    path('contact/', views.contact,name="contact"),
    path('doctors/', views.doctors,name="doctors"),
    path('department/', views.department,name="department"),
    path('booking/', views.booking,name="booking"),
    path('login/', views.Login,name="login"),
    path('conformation/', views.conform,name="conform"),
    # path('sum/', views.sum, name='sum'),
]