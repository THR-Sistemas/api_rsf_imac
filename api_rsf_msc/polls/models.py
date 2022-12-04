from django.db import models

# Create your models here.
from django.db import models
import datetime
import uuid
# Create your models here.

idUser = uuid.uuid4()

class role(models.Model):
    id = models.UUIDField(primary_key=True,default=idUser,editable=False, unique=True)
    name = models.CharField(max_length=100)

class RegisterUser(models.Model):
    id = models.UUIDField(primary_key=True,editable=False, unique=True)
    name = models.CharField(max_length=100)
    documentsNumber = models.CharField(max_length=14)
    email = models.EmailField(max_length=255, unique=True)
    password = models.CharField(max_length=100)
    rgSSP = models.CharField(max_length=100)
    birthDate = models.DateTimeField
    cellphone = models.CharField(max_length=14)
    role = models.ForeignKey(role, on_delete=models.CASCADE, null = False)

    def __str__(self):
        return self.id, self.name

class Notifications(models.Model):
    id = models.UUIDField(primary_key=True, default=idUser, editable=False, unique=True)
    header = models.CharField(max_length=100)
    createdDate = models.DateTimeField
    content = models.CharField(max_length=100)
    read = models.BooleanField

class Properties(models.Model):
    id = models.UUIDField(primary_key=True,default=idUser,editable=False, unique=True)
    type = models.CharField(max_length=100)
    name = models.CharField(max_length=100)
    institution = models.CharField(max_length=10)
    zip_code = models.IntegerField
    number = models.IntegerField
    neighborhood = models.CharField(max_length=100)
    complement = models.CharField(max_length=10)
    state = models.CharField(max_length=10)
    city = models.CharField(max_length=20)

class LocalRepresentative(models.Model):
    id = models.UUIDField(primary_key=True, default=idUser, editable=False)
    name = models.CharField(max_length=100)
    documentNumber = models.CharField(max_length=14)
    rgSsp = models.CharField(max_length=14)
    representationFunction = models.CharField(max_length=100)
    cellphone = models.CharField(max_length=14)
    email = models.EmailField()
    zip_code = models.CharField(max_length=10)
    address = models.CharField(max_length=100)
    numberLocal = models.IntegerField
    neighborhood = models.CharField(max_length=100)
    state = models.CharField(max_length=10)
    city = models.CharField(max_length=10)
    properties = models.ForeignKey(Properties, on_delete=models.CASCADE, null=False)

class Owner(models.Model):
    id = models.UUIDField(primary_key=True, default=idUser, editable=False, unique=True)
    applicationTpe = models.CharField(max_length=100)
    documentsNumber = models.CharField(max_length=14)
    email = models.EmailField()
    name = models.CharField(max_length=100)
    rgSSP = models.CharField(max_length=100)
    birthDate = models.DateTimeField
    cellphone = models.CharField(max_length=14)
    nationality = models.CharField(max_length=20)
    maritalStatus = models.CharField(max_length=20)
    nativity = models.CharField(max_length=20)
    Properties = models.ForeignKey(Properties, on_delete=models.CASCADE, null = False)

class Address(models.Model):
    id = models.UUIDField(primary_key=True, default=idUser, editable=False, unique=True)
    addressType = models.CharField(max_length=100)
    buildingType = models.CharField(max_length=20)
    zip_code = models.IntegerField
    address = models.CharField(max_length=14)
    number = models.IntegerField
    neighborhood = models.CharField(max_length=14)
    complement = models.CharField(max_length=20)
    state = models.CharField(max_length=20)
    city = models.CharField(max_length=20)
    Owner = models.ForeignKey(Owner, on_delete=models.CASCADE, null = False)








