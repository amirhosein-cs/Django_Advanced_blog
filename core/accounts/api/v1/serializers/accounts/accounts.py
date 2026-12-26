from rest_framework import serializers, exceptions
from django.contrib.auth.password_validation import validate_password
from django.contrib.auth import get_user_model

User = get_user_model()

class RegistrationSerializer(serializers.ModelSerializer):

    password1 = serializers.CharField(write_only=True)
    class Meta:
        model = User
        fields = ['email','password','password1']


    def validate(self, attrs):
        if attrs.get('password') != attrs.get('password1'):
            raise serializers.ValidationError({'password':'Not matched'})
        try:
            validate_password(attrs['password'])
        except exceptions.ValidationError as e:
            raise serializers.ValidationError({'password':e.messages})
        return super().validate(attrs)


    def create(self, validated_data):
        validated_data.pop('password1', None)
        return  User.objects.create_user(**validated_data)



class ChangePasswordApiSerializer(serializers.Serializer):
    """
    Serializer for password change endpoint.
    """
    model = User
    old_password = serializers.CharField(required=True)
    new_password1 = serializers.CharField(required=True)
    new_password2 = serializers.CharField(required=True)
    def validate(self, attrs):

        if attrs.get('new_password1') != attrs.get('new_password2'):
            raise serializers.ValidationError({'password':'Passwords do not match.'})
        try:
            validate_password(attrs.get('new_password1'))
        except exceptions.ValidationError as e:
            raise serializers.ValidationError({'password':e.messages})

        return attrs
'''
class ChangePasswordSerializer(serializers.Serializer):

    old_password = serializers.CharField(required=True)
    new_password = serializers.CharField(required=True)
    new_password1 = serializers.CharField(required=True)

    def validate(self, attrs):
        if attrs.get("new_password") != attrs.get("new_password1"):
            raise serializers.ValidationError({"detail": "passswords doesnt match"})

        try:
            validate_password(attrs.get("new_password"))
        except exceptions.ValidationError as e:
            raise serializers.ValidationError({"new_password": list(e.messages)})

        return super().validate(attrs)
'''
