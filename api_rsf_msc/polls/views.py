import json

from rest_framework.permissions import IsAuthenticated
from django.http import HttpResponse
from django.contrib.auth import get_user_model
from .Serializer.serializer import Register,PasswordChangeSerializer,CreateProprietes, CreateNotifications, CreateLocalRepresentative,CreateOwner
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status
from rest_framework.viewsets import ModelViewSet
from django.shortcuts import get_object_or_404
from .models import RegisterUser
from .Serializer.serializer import MyTokenObtainPairSerializer
from rest_framework.permissions import AllowAny
from rest_framework_simplejwt.views import TokenObtainPairView
from django.contrib.auth import authenticate, login, logout

from django.views.decorators.csrf import ensure_csrf_cookie

from .utils import get_tokens_for_user
# Create your views here.



User = get_user_model()


class MyObtainTokenPairView(TokenObtainPairView):
    permission_classes = (AllowAny,)
    serializer_class = MyTokenObtainPairSerializer

class ClientesAPIv2ViewSet(ModelViewSet):
    queryset = RegisterUser.objects.all()
    serializer_class = Register
    pagination_class = None
    permission_classes = [IsAuthenticated]
    http_method_names = ['get', 'options', 'head', 'patch', 'post', 'delete']

    def get_serializer_class(self):
        return super().get_serializer_class()
    def get_serializer(self, *args, **kwargs):
        return super().get_serializer_class(*args, **kwargs)

    def get_object(self):
        pk = self.kwargs.get('pk','')
        obj = get_object_or_404(
            self.get_queryset(),
            pk = pk
        )
        self.check_object_permissions(self.request,obj)

        return obj

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data= request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        headers = self.get_success_headers(serializer.data)
        return Response(
            request.data,
            status=status.HTTP_201_CREATED,
            headers= headers
        )
    def list(self, request, *args, **kwargs):
        return super().list(request, *args, **kwargs)

    def partial_update(self, request, *args, **kwargs):
        user = self.get_object()
        serializer = Register(
            instance= user,
            data=request.data,
            many=False,
            context={'request': request},
            partial=True,

        )
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(
            serializer.data
        )

@api_view(["GET"])
def apiOverview(request):
    api_url = {
        "List": "/api_rsf_msc/list",
        "Detail": "/api_rsf_msc/detail/<str:pk>",
        "Create": "/api_rsf_msc/create",
        "Update": "/api_rsf_msc/update",
        "Delete": "/api_rsf_msc/delete"
    }
    return Response(api_url)



class create_user(APIView):
    def post(self,request):
        serializer = Register(context={'request': request}, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(["GET"])
def user_list(request):
    user = RegisterUser.objects.get()
    serializer = Register(user, many=False)
    return Response(serializer.data)

@api_view(["GET"])
def user_detail(request,pk):
    user = RegisterUser.objects.all(id=pk)
    serialiazer = Register(user,many=False)
    return Response(serialiazer.data)


@api_view(["PATCH"])
def user_update(request,pk):
    user = RegisterUser.objects.get(id=pk)
    serializer = Register(instance=user,data=request.data)

    if serializer.is_valid():
        serializer.save()

    return  Response(serializer.data)


@api_view(["DELETE"])
def user_delete(request,pk):
    user = RegisterUser.objects.get(id=pk)
    user.delete()
    return Response("excluido")


class login(APIView):
    def post(self, request):
        if 'cpf' not in request.data or 'password' not in request.data:
            return Response({'msg': 'Credentials missing'}, status=status.HTTP_400_BAD_REQUEST)
        cpf = request.POST['email']
        password = request.POST['password']
        user = authenticate(request, cpf=cpf, password=password)
        if user is not None:
            login(request, user)
            auth_data = get_tokens_for_user(request.user)
            return Response({'msg': 'Login Success', **auth_data}, status=status.HTTP_200_OK)
        return Response({'msg': 'Invalid Credentials'}, status=status.HTTP_401_UNAUTHORIZED)

class loginout(APIView):
    def post(self, request):
        logout(request)
        return Response({'msg': 'Successfully Logged out'}, status=status.HTTP_200_OK)

class changePassword(APIView):
    class ChangePasswordView(APIView):
        permission_classes = [IsAuthenticated, ]

    def post(self, request):
        serializer = PasswordChangeSerializer(context={'request': request}, data=request.data)
        serializer.is_valid(raise_exception=True) #Another way to write is as in Line 17
        request.user.set_password(serializer.validated_data['new_password'])
        request.user.save()
        return Response(status=status.HTTP_204_NO_CONTENT)
#creates
class create_proprieties(APIView):
    def post(self,request):
        serializer = CreateProprietes(context={'request': request}, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CRETED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class create_notifications(APIView):
    def post(request):
        serializer = CreateNotifications(context={'request': request}, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CRETED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class create_owner(APIView):
    def post(self,request):
        serializer = CreateOwner(context={'request': request}, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CRETED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


'''def readynotifications(request):
    return HttpResponse("readynotifications")




def allnotifications(request):
    return HttpResponse("allnotifications")


def allSolicitations(request):
    return HttpResponse("allSolicitations")





def rota_valid_car(request):
    return HttpResponse("validCar")

def valid_user(request):
    return HttpResponse("valid_user")'''