"""
URL configuration for core project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from home.views import index, home, about,contact, success_page
from vege.views import recipe,delete_recipe,update_recipe,login_recipe,register_recipe,logout_recipe,get_student_report,student_report_detail
# for showing media files that was stored in the local folder
from django.conf.urls.static import static
from django.conf import settings
from django.contrib.staticfiles.urls import staticfiles_urlpatterns
       

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', index, name='index'), 
    path('success/', success_page, name='success'),
    path('home/', home, name='home'),
    path('contact/', contact, name='contact'),
    path('about/', about, name='about'),
    path('recipe/', recipe, name='recipe'),
    path ('delete_recipe/<int:recipe_id>/', delete_recipe, name='delete_recipe'),
    path('update_recipe/<int:recipe_id>/', update_recipe, name='update_recipe'),
    # path('recipe/', search_recipe, name='search_recipe'),
    path('login_recipe/', login_recipe,name='login_page'),
    path('register_recipe/',register_recipe,name='register_page'),
    path('logout_recipe/', logout_recipe, name='logout_page'),
    path('get_student_report/', get_student_report, name='get_student_report'),
    path('student_report_detail/<student_id>/', student_report_detail, name='student_report_detail'),
]

# for showing media files that was stored in the local folder
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

urlpatterns += staticfiles_urlpatterns()
