
from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password
from django.db import transaction
from rest_framework import serializers

from companies.models import Company
from .models import UserProfile


class CompanySignupSerializer(serializers.Serializer):

    company_name = serializers.CharField(max_length=255)
    company_email = serializers.EmailField()
    address = serializers.CharField(required=False, allow_blank=True)
    phone = serializers.CharField(required=False, allow_blank=True)

    username = serializers.CharField(max_length=150)
    email = serializers.EmailField()
    password = serializers.CharField(
        write_only=True,
        validators=[validate_password]
    )

    def validate_company_email(self, value):
        if Company.objects.filter(email__iexact=value).exists():
            raise serializers.ValidationError(
                "A company with this email already exists."
            )
        return value

    def validate_username(self, value):
        if User.objects.filter(username__iexact=value).exists():
            raise serializers.ValidationError(
                "This username is already taken."
            )
        return value

    def validate_email(self, value):
        if User.objects.filter(email__iexact=value).exists():
            raise serializers.ValidationError(
                "This email is already registered."
            )
        return value

    def validate_password(self, value):
        validate_password(value)
        return value

    @transaction.atomic
    def create(self, validated_data):

        company = Company.objects.create(
            name=validated_data['company_name'],
            email=validated_data['company_email'],
            address=validated_data.get('address', ''),
            phone=validated_data.get('phone', '')
        )

        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data['email'],
            password=validated_data['password']
        )

        UserProfile.objects.create(
            user=user,
            company=company,
            role='ADMIN'
        )

        return {
            'company': company,
            'user': user
        }

    def to_representation(self, instance):
        return {
            'message': 'Company registered successfully!',
            'company': {
                'id': instance['company'].id,
                'name': instance['company'].name,
                'email': instance['company'].email
            },
            'user': {
                'id': instance['user'].id,
                'username': instance['user'].username,
                'email': instance['user'].email,
                'role': instance['user'].profile.role
            }
        }

class InviteUserSerializer(serializers.Serializer):
    username = serializers.CharField(max_length=150)
    email = serializers.EmailField()
    password = serializers.CharField(
        write_only=True,
        validators=[validate_password]
    )
    role = serializers.ChoiceField(
        choices=['MANAGER', 'STAFF']
    )

    def validate_username(self, value):
        if User.objects.filter(username__iexact=value).exists():
            raise serializers.ValidationError(
                "This username is already taken."
            )
        return value

    def validate_email(self, value):
        if User.objects.filter(email__iexact=value).exists():
            raise serializers.ValidationError(
                "This email is already registered."
            )
        return value

    def create(self, validated_data):
        request = self.context['request']
        company = request.user.profile.company

        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data['email'],
            password=validated_data['password']
        )

        UserProfile.objects.create(
            user=user,
            company=company,
            role=validated_data['role']
        )

        return user

class InviteUserSerializer(serializers.Serializer):
    username = serializers.CharField(max_length=150)
    email = serializers.EmailField()
    password = serializers.CharField(
        write_only=True,
        validators=[validate_password]
    )
    role = serializers.ChoiceField(
        choices=['MANAGER', 'STAFF']
    )

    def validate_username(self, value):
        if User.objects.filter(username__iexact=value).exists():
            raise serializers.ValidationError(
                "This username is already taken."
            )
        return value

    def validate_email(self, value):
        if User.objects.filter(email__iexact=value).exists():
            raise serializers.ValidationError(
                "This email is already registered."
            )
        return value

    def create(self, validated_data):
        request = self.context['request']
        company = request.user.profile.company

        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data['email'],
            password=validated_data['password']
        )

        UserProfile.objects.create(
            user=user,
            company=company,
            role=validated_data['role']
        )

        return user

class InviteUserSerializer(serializers.Serializer):
    username = serializers.CharField(max_length=150)
    email = serializers.EmailField()
    password = serializers.CharField(
        write_only=True,
        validators=[validate_password]
    )
    role = serializers.ChoiceField(
        choices=['MANAGER', 'STAFF']
    )

    def validate_username(self, value):
        if User.objects.filter(username__iexact=value).exists():
            raise serializers.ValidationError(
                "This username is already taken."
            )
        return value

    def validate_email(self, value):
        if User.objects.filter(email__iexact=value).exists():
            raise serializers.ValidationError(
                "This email is already registered."
            )
        return value

    def create(self, validated_data):
        request = self.context['request']
        company = request.user.profile.company

        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data['email'],
            password=validated_data['password']
        )

        UserProfile.objects.create(
            user=user,
            company=company,
            role=validated_data['role']
        )

        return user
