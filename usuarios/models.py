
from django.db import models
from django.contrib.auth.models import (
    AbstractBaseUser,
    PermissionsMixin,
    BaseUserManager
)
from django.utils import timezone

# Create your models here.

# Cuando se utiliza BaseUserManager cuando se usa AbstractBaseUser 
class UsuarioManager(BaseUserManager):

    # Funcion de crear usurio
    def create_user(self, correo, usuario, password=None, **extra_fields):
        if not correo:
            """ Se valida que el correo se haya ingresado """
            raise ValueError("El correo es obligatorio")

        # Si la validacion se cumple procede a lo siguiente
        # se estandariza el formato del correo
        correo = self.normalize_email(correo)
        # Almaceno la informacion en la variable usar
        user = self.model(correo=correo, usuario=usuario, **extra_fields)
        # luego se hashea para mayor seguridad en los datos
        user.set_password(password)
        # aqui se guarda en la base de datos
        user.save(using=self._db)
        return user

    # Se crea la funcion de superusuario con los datos 
    def create_superuser(self, correo, usuario, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)

        return self.create_user(correo, usuario, password, **extra_fields)

class EstadoUsuario(models.TextChoices):
    ACTIVO = 'ACTIVO', 'Activo'
    INACTIVO = 'INACTIVO', 'Inactivo'
    BLOQUEADO = 'BLOQUEADO', 'Bloqueado'


class RolUsuario(models.TextChoices):
    ADMINISTRADOR = 'ADMIN', 'Administrador'
    USUARIO = 'USER', 'Usuario'


class Usuario(AbstractBaseUser, PermissionsMixin):

    id = models.BigAutoField(primary_key=True)

    usuario = models.CharField(
        max_length=100,
        unique=True
    )

    correo = models.EmailField(
        max_length=100,
        unique=True
    )

    estado = models.CharField(
        max_length=15,
        choices=EstadoUsuario.choices,
        default=EstadoUsuario.ACTIVO
    )

    rol = models.CharField(
        max_length=10,
        choices=RolUsuario.choices,
        default=RolUsuario.USUARIO
    )

    fecha_registro = models.DateTimeField(
        default=timezone.now
    )

    fecha_ultima_sesion = models.DateTimeField(
        null=True,
        blank=True
    )

    email_verificado = models.BooleanField(
        default=False
    )

    # Campos requeridos por Django admin
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)

    objects = UsuarioManager()

    USERNAME_FIELD = 'correo'
    REQUIRED_FIELDS = ['usuario']

    def __str__(self):
        return self.correo
    

