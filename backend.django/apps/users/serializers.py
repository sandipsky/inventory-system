from django.contrib.auth.password_validation import validate_password
from rest_framework import serializers

from apps.roles.models import Operation, Role
from .models import User


class MeSerializer(serializers.ModelSerializer):
    user_id = serializers.IntegerField(source='id')
    role_id = serializers.IntegerField(source='role.id', read_only=True, default=None)
    role_name = serializers.CharField(source='role.name', read_only=True, default=None)
    permissions = serializers.SerializerMethodField()

    class Meta:
        model = User
        fields = ['user_id', 'username', 'full_name', 'email', 'role_id', 'role_name', 'permissions']

    def get_permissions(self, user):
        # A superuser holds every operation, like HasOperation allows
        if user.is_superuser:
            return list(Operation.objects.values_list('name', flat=True))
        if user.role is None or not user.role.is_active:
            return []
        return list(user.role.operations.values_list('name', flat=True))


class UserSerializer(serializers.ModelSerializer):
    # Sent as role_id, saved to user.role
    role_id = serializers.PrimaryKeyRelatedField(source='role', queryset=Role.objects.all())
    role_name = serializers.CharField(source='role.name', read_only=True, default=None)
    # write_only: accepted on save, never returned
    password = serializers.CharField(write_only=True, required=False, allow_blank=True)

    class Meta:
        model = User
        fields = ['id', 'username', 'full_name', 'email', 'password', 'gender', 'contact',
                  'remarks', 'is_active', 'is_account_locked', 'role_id', 'role_name', 'image_url']
        read_only_fields = ['is_account_locked', 'image_url']

    def validate_password(self, value):
        if value:
            validate_password(value)  # the rules in settings.AUTH_PASSWORD_VALIDATORS
        return value

    def validate(self, data):
        # Creating needs a password; on update a blank one keeps the current password
        if self.instance is None and not data.get('password'):
            raise serializers.ValidationError({'password': 'This field is required.'})
        return data

    def create(self, validated_data):
        return User.objects.create_user(**validated_data)  # hashes the password

    def update(self, user, validated_data):
        password = validated_data.pop('password', '')
        for field, value in validated_data.items():
            setattr(user, field, value)
        if password:
            user.set_password(password)
        user.save()
        return user
