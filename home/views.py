from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def index(request):
 
    return render(request, 'index.html',)

def about(request):
    return render(request, 'about.html')

def login(request):
    return render(request, 'login.html')

def patient(request):
    return render(request, 'patient.html')

def doctor(request):
    return render(request, 'doctor.html')

def staff(request):
    return render(request, 'staff.html')

def booking(request):
    return render(request, 'booking.html')

def department(request):
    return render(request, 'department.html')

def contact(request):
    return render(request, 'contact.html')

def register(request):
    return render(request, 'register.html')