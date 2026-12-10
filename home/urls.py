from django.urls import path, include
from . import views
urlpatterns = [
    path('', views.index ),
    path('about/', views.about,name='about'),
    path('login/', views.login,name ='login'),
    path('contact/', views.contact,name ='contact'),
    path('patient/', views.patient,name='patient' ),
    path('doctor/', views.doctor,name='doctor' ),
    path('staff/', views.staff,name='staff' ),
    path('booking/', views.booking, name='booking' ),
    path('department/', views.department , name ='department'),
    path('register/', views.register,name='register'),
    path('patient_profile/',views.patient_profile,name='patient_profile'),
    path('doctorview/',views.doctorview,name='doctorview'),
    path('chatbot/',views.chatbot,name='chatbot'),
    path('doctor_patient/',views.doctor_patient,name='doctor_patient'),
    path('doctor_leave/',views.doctor_leave,name='doctor_leave'),
    path('doctor_profile/',views.doctor_profile,name='doctor_profile'),
    path('schedule/',views.schedule,name='schedule'),
    path('patientview/',views.patientview,name='patientview'),
    path('livetoken_manage/',views.livetoken_manage,name='livetoken_manage'),
    path('manage_doctors/',views.manage_doctors,name='manage_doctors'),
    path('manage_departments/',views.manage_departments,name='manage_departments'),
    path('profile_update_p/',views.profile_update_p,name='profile_update_p'),
    path('reset_pass/',views.reset_pass,name='reset_pass'),
    path('profile_update_d/',views.profile_update_d,name='profile_update_d'),
        
]

