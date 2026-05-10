from django.contrib import admin
from django.urls import include, path
from drones import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.dashboard, name='dashboard'),
    path('drones/', include('drones.urls')),
    path('missions/', include(('mission.urls', 'mission'), namespace='mission')),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('signup/', views.signup_view, name='signup'),
]

