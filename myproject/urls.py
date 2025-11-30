from django.contrib import admin
from django.urls import path
from myapp import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('login/', views.login_view, name='login'),
    path('users/', views.user_list_view, name='user_list'),
    path('logout/', views.logout_view, name='logout'),
]