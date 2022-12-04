from django.urls import path


from rest_framework_simplejwt.views import TokenObtainPairView
from .views import (create_user,create_owner,create_notifications,login,loginout, MyTokenObtainPairSerializer,changePassword,create_proprieties)

urlpatterns =[
    path('create_user',create_user, name="Create User"),
    path('login', login, name='register'),
    path('loginout', loginout, name='register'),
    path('create_proprieties', create_proprieties, name='register'),
    path('create_notifications',create_notifications.as_view(), name='notifications'),
    path('create_owner', create_owner, name='owner'),
    path('changePassword', changePassword.as_view(), name='register'),


]

