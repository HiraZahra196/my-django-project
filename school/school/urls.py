
from django.contrib import admin
from django.urls import path
from school import views

urlpatterns = [

    # Admin
    path('admin/', admin.site.urls),

    # Student Profile
    path('', views.intro, name='home'),
    path('intro/', views.intro, name='intro'),

    # Contact
    path('contact/', views.contact, name='contact'),
    path('contact-submit/', views.contact_submit, name='contact_submit'),
    path('contact-details/', views.contact_details, name='contact_details'),
    path('aboutus/', views.aboutus, name='aboutus'),

    # Registration
    path('registration/', views.registration, name='registration'),
    path('registration-submit/', views.registration_submit, name='registration_submit'),
    path('registration-details/', views.registration_details, name='registration_details'),
        path('students/', views.students_page, name='students'),
    path('students/<int:student_id>/', views.student_detail, name='student_detail'),

]
