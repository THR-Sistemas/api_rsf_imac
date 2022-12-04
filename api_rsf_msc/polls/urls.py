from django.urls import path


from rest_framework_simplejwt.views import TokenObtainPairView
from .views import create_user,create_owner,create_notifications,create_proprieties,login,loginout, MyTokenObtainPairSerializer,changePassword

urlpatterns =[
    path('create_user',create_user.as_view(), name="Create User"),
    path('login', login.as_view(), name='register'),
    path('loginout', loginout.as_view(), name='register'),
    path('changePassword', changePassword.as_view(), name='register'),



]

