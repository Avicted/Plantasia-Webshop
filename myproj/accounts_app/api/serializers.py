from django.contrib.auth.models import User
from django.db import IntegrityError
from rest_framework import serializers
from rest_framework.exceptions import ValidationError


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('username', 'email')


class RegisterSerializer(serializers.Serializer):
    username = serializers.CharField(
        max_length=150,
        required=True
    )
    email = serializers.EmailField(required=True)
    password1 = serializers.CharField(write_only=True)
    password2 = serializers.CharField(write_only=True)

    def validate(self, data):
        '''
        Check if the password1 and password2 are equal.
        '''
        if data['password1'] != data['password2']:
            raise serializers.ValidationError("The two password fields didn't match.")
        return data

    def get_cleaned_data(self):
        '''
        Return data validated by the serializer
        '''
        return {
            'username': self.validated_data.get('username', ''),
            'password1': self.validated_data.get('password1', ''),
            'email': self.validated_data.get('email', ''),
        }

    def save(self, request):
        '''
        Create and return a User object based on validated data.
        '''
        cleaned_data = self.get_cleaned_data()
        try:
            user = User.objects.create_user(
                username=cleaned_data["username"],
                email=cleaned_data["email"],
                password=cleaned_data['password1']
            )
        except IntegrityError as e:
            if 'unique constraint' in str(e).lower():
                raise ValidationError("User already exists with the same username.")
            else:
                raise ValidationError("Error occurred. User was not created.")
        return user