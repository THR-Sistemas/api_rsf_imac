from rest_framework import serializers
from rest_framework.validators import UniqueValidator
from django.contrib.auth.password_validation import validate_password
from ..models import RegisterUser, Properties, Notifications, LocalRepresentative, Owner, Address

from rest_framework_simplejwt.serializers import TokenObtainPairSerializer

class MyTokenObtainPairSerializer(TokenObtainPairSerializer):

    @classmethod
    def get_token(cls, user):
        token = super(MyTokenObtainPairSerializer, cls).get_token(user)

        # Add custom claims
        token['username'] = user.username
        return token

class Register(serializers.ModelSerializer):
    email = serializers.EmailField(
        required=True,
        validators=[UniqueValidator(queryset=RegisterUser.objects.all())]
    )
    password = serializers.CharField(write_only=True, required=True, validators=[validate_password])
    documentsNumber = serializers.CharField(required=True)
    password = serializers.CharField(write_only=True, required=True, validators=[validate_password])
    documentsNumber = serializers.CharField(required=True)
    rgSSP = serializers.CharField(max_length=17)
    birthDate = serializers.DateTimeField
    cellphone = serializers.CharField(max_length=14)
    role = serializers.UUIDField


    class Meta:
        model = RegisterUser
        fields = ('id',
                  'name',
                  'documentsNumber',
                  'email',
                  'rgSSP',
                  'birthDate',
                  'cellphone',
                  'role',
                  'password')


    def create(self, validated_data):
        return RegisterUser(**validated_data)


        user.set_password(validated_data['password'])
        user.save()

        return user


class CreateProprietes(serializers.ModelSerializer):
    class Meta:
        model = Properties
        fields = (
            'id',
            'type',
            'name',
            'institution',
            'zip_code',
            'number',
            'neighborhood',
            'complement',
            'state',
            'city',
        )

    def create(self, validated_data):
        properties = Properties.Objects.create_proprietes(type=validated_data['type'],
                                                          name=validated_data['name'],
                                                          institution=validated_data['institution'],
                                                          zip_code=validated_data['zip_code'],
                                                          number=validated_data['number'],
                                                          neighborhood=validated_data['neighborhood'],
                                                          complement=validated_data['complement'],
                                                          state=validated_data['state'],
                                                          city=validated_data['city'])
        return properties


class CreateNotifications(serializers.ModelSerializer):
    class Meta:
        model = Notifications
        fields = (
            'id',
            'header',
            'createdDate',
            'content',
            'read',
        )

    def create(self, validated_data):
        notificaties = Notifications.Objects.create_proprietes(header=validated_data['header'],
                                                                  createdDate=validated_data['createdDate'],
                                                                  content=validated_data['content'],
                                                                  read= validated_data['read'])
        return notificaties

class CreateLocalRepresentative(serializers.ModelSerializer):
    class Meta:
        model = LocalRepresentative
        fields = (
            'id',
            'name',
            'zip_code',
            'number',
            'neighborhood',
            'state',
            'city',
            'documentNumber',
            'rgSsp' ,
            'representationFunction' ,
            'cellphone',
            'email',
            'address',
            'numberLocal',
            'properties',
        )

    def create(self, validated_data):
        local = LocalRepresentative.Objects.create_proprietes(
            name=validated_data['name'],
            zip_code=validated_data['zip_code'],
            number=validated_data['number'],
            neighborhood=validated_data['neighborhood'],
            state=validated_data['state'],
            city=validated_data['city'],
            documentNumber=validated_data['documentNumber'],
            rgSsp=validated_data['rgSsp'] ,
            representationFunction =validated_data['representationFunction'] ,
            cellphone=validated_data['cellphone'],
            email=validated_data['email'],
            address=validated_data['address'],
            numberLocal=validated_data['numberLocal'],
            properties=validated_data['properties'])

        return local


class CreateOwner(serializers.ModelSerializer):
    class Meta:
        model = Owner
        fields = ('id',
                  'applicationTpe',
                  'documentsNumber',
                  'email',
                  'name',
                  'rgSSP',
                  'birthDate',
                  'cellphone',
                  'nationality',
                  'maritalStatus',
                  'nativity',
                  'Properties',
        )

    def create(self, validated_data):
        owner = Properties.Objects.create_proprietes(applicationTpe=validated_data['applicationTpe'],
                                                     documentsNumber=validated_data['documentsNumber'],
                                                     email=validated_data['email'],
                                                     name=validated_data['name'],
                                                     rgSSP=validated_data['rgSSP'],
                                                     birthDate=validated_data['birthDate'],
                                                     cellphone=validated_data['cellphone'],
                                                     maritalStatus=validated_data['maritalStatus'],
                                                     nationality=validated_data['nativity'],
                                                     Properties=validated_data['Properties'])
        return owner
class CreateAddress(serializers.ModelSerializer):
    class Meta:
        model = Address
        fields = (
            'id',
            'addressType',
            'buildingType',
            'zip_code',
            'address',
            'number',
            'neighborhood',
            'complement',
            'state',
            'city',
            'Owner',
        )

    def create(self, validated_data):
        address = Address.Objects.create_proprietes(addressType=validated_data['addressType'],
                                                    buildingType=validated_data['buildingType'],
                                                    zip_code=validated_data['zip_code'],
                                                    address=validated_data['address'],
                                                    number=validated_data['number'],
                                                    neighborhood=validated_data['neighborhood'],
                                                    complement=validated_data['complement'],
                                                    state=validated_data['state'],
                                                    city=validated_data['city'],
                                                    Owner=validated_data['Owner'])
        return address

class PasswordChangeSerializer(serializers.Serializer):
    current_password = serializers.CharField(style={"input_type": "password"}, required=True)
    new_password = serializers.CharField(style={"input_type": "password"}, required=True)

    def validate_current_password(self, value):
        if not self.context['request'].user.check_password(value):
            raise serializers.ValidationError({'current_password': 'Does not match'})
        return value


