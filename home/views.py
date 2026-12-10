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

def doctorview(request):
    return render(request, 'doctorview.html')

def patient_profile(request):
    return render(request, 'patient_profile.html')

def chatbot(request):
    return render(request, 'chatbot.html')

def doctor_patient(request):
    return render(request, 'doctor_patient.html')

def doctor_leave(request):
    return render(request, 'doctor_leave.html')

def doctor_profile(request):
    return render(request, 'doctor_profile.html')

def patientview(request):
    return render(request, 'patientview.html')

def livetoken_manage(request):
    return render(request, 'livetoken_manage.html')

def schedule(request):
    return render(request, 'schedule.html')

def manage_doctors(request):
    return render(request, 'manage_doctors.html')

def manage_departments(request):
    return render(request, 'manage_departments.html')

def profile_update_p(request):
    return render(request, 'profile_update_p.html')

def reset_pass(request):
    return render(request, 'reset_pass.html')

def profile_update_d(request):
    return render(request, 'profile_update_d.html')

def doctor_details(request):
    return render(request, 'doctor_details.html')

def patient_history(request):
    return render(request, 'patient_history.html')

def manage_policies(request):
    return render(request, 'manage_policies.html')

def manage_staff(request):
    return render(request, 'manage_staff.html')

def walkin_booking(request):
    return render(request, 'walkin_booking.html')

def view_token(request):
    return render(request, 'view_token.html')

def reschedule(request):
    return render(request, 'reschedule.html')