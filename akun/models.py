import uuid
from django.db import models
from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin, BaseUserManager


class AkunPenggunaManager(BaseUserManager):
    def create_user(self, email, password=None):
        if not email:
            raise ValueError("Email wajib diisi.")

        email = self.normalize_email(email)

        user = self.model(
            email=email,
            aktif=True,
        )

        user.set_password(password)
        user.save(using=self._db)
        return user


class AkunPengguna(AbstractBaseUser, PermissionsMixin):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    email = models.EmailField(unique=True)
    nama = models.CharField(max_length=100, blank=True)
    aktif = models.BooleanField(default=True)
    dibuat_pada = models.DateTimeField(auto_now_add=True)

    objects = AkunPenggunaManager()

    USERNAME_FIELD = "email"

    def __str__(self):
        return self.email
