from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path("employee_dashboard/", include("employees.urls")),
    path("departments_dashboard/", include("departments.urls")),
    path("", include("homepage.urls")),
    
    
]
