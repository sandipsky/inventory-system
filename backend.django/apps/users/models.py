from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin
from django.db import models


class UserManager(BaseUserManager):
    def create_user(self, username, email, password=None, **extra):
        user = self.model(username=username, email=self.normalize_email(email), **extra)
        user.set_password(password)  # hashes it
        user.save()
        return user

    def create_superuser(self, username, email, password=None, **extra):
        extra.setdefault('is_staff', True)
        extra.setdefault('is_superuser', True)
        return self.create_user(username, email, password, **extra)


class User(AbstractBaseUser, PermissionsMixin):
    # AbstractBaseUser already gives: password, last_login
    username = models.CharField(max_length=100, unique=True)
    full_name = models.CharField(max_length=150, blank=True)
    email = models.EmailField(unique=True)
    gender = models.CharField(max_length=20, blank=True)
    contact = models.CharField(max_length=30, blank=True)
    image_url = models.CharField(max_length=255, blank=True)
    is_active = models.BooleanField(default=True)
    is_account_locked = models.BooleanField(default=False)
    failed_attempt = models.PositiveIntegerField(default=0)
    lock_time = models.DateTimeField(null=True, blank=True)
    remarks = models.TextField(blank=True)
    # PROTECT: a role that users still have can't be deleted
    role = models.ForeignKey('roles.Role', null=True, blank=True,
                             on_delete=models.PROTECT, related_name='users')
    is_staff = models.BooleanField(default=False)  # only so /admin works

    objects = UserManager()

    USERNAME_FIELD = 'username'
    REQUIRED_FIELDS = ['email']

    def __str__(self):
        return self.username

    class Meta:
        db_table = 'users'
        ordering = ['id']
