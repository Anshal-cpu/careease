from django.urls import path, include
from . import views
urlpatterns = [
    path('', views.index ),
    path('about/', views.about,name='about'),
    path('login/', views.login,name ='login'),
    path('contact/', views.contact,name ='contact'),
    path('patient/', views.patient ),
    path('doctor/', views.doctor ),
    path('staff/', views.staff ),
    path('booking/', views.booking ),
    path('department/', views.department ),
    path('register/', views.register,name='register'),
]
