from django.contrib import admin
from django.urls import path
from school.views import intro
from school import views

urlpatterns = [
    path('admin/', admin.site.urls),
     

    path('intro/', views.intro),
    path('contact/', views.contact),
    path('registration/', views.registration),

]
