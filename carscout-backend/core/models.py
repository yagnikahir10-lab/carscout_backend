from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, UserManager


class User(AbstractBaseUser):

    class GenderChoices(models.TextChoices):
        MALE = 'male', 'Male'
        FEMALE = 'female', 'Female'
        OTHER = 'other', 'Other'

    email = models.EmailField(unique=True)
    name = models.CharField(max_length=50, null=True, blank=True)
    phone_number = models.CharField(max_length=15, null=True, blank=True)

    gender = models.CharField(
        max_length=10,
        choices=GenderChoices.choices,
        null=True,
        blank=True
    )

    role_choice = (
        ('seller', 'seller'),
        ('buyer', 'buyer'),
    )
    role = models.CharField(max_length=10, choices=role_choice, default='buyer')

    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    is_admin = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    objects = UserManager()

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = []

    def has_perm(self, perm, obj=None):
        return self.is_admin

    def has_module_perms(self, app_label):
        return self.is_admin

    def __str__(self):
        return self.email
    
from django.db import models
from django.conf import settings


from django.db import models
from django.conf import settings


class Profile(models.Model):

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    email_otp = models.CharField(
        max_length=6,
        blank=True,
        null=True
    )

    otp_verified = models.BooleanField(
        default=False
    )

    def __str__(self):
        return self.user.email
    
    
    
    