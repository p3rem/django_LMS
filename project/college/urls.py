from django.urls import path
from . import views

urlpatterns = [
    path('', views.login, name='home'),
    path('login/', views.login, name='login'),
    path('login_check/', views.login_check, name='login_check'),
    path('index/', views.index, name='index'),
    path('index', views.index, name='index_alt'),
    path('register/', views.studentinfo, name='register'),
    path('student/', views.studentinfo, name='studentinfo'),
    path('add_about/', views.add_about, name='add_about'),
    path('aboutus/', views.aboutusinfo, name='aboutusinfo'),
    path('contactus/', views.contactusinfo, name='contactusinfo'),
    path('add_college_contact/', views.add_college_contact, name='add_college_contact'),
    path('add_admin/', views.add_admin, name='add_admin'),
    path('admin_privileges/', views.admin_privileges, name='admin_privileges'),
    path('adprev/', views.admin_privileges, name='adprev'),
    path('search/', views.search, name='search'),
    path('logout/', views.logout, name='logout'),
]