from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from django.db import IntegrityError
from .models import Usuario

def registrar_usuario(usuario, correo, password):
    """
    Servicio de aplicación para registrar un usuario.
    """

    if not usuario or not correo or not password:
        raise ValidationError("Todos los campos son obligatorios.")

    if Usuario.objects.filter(correo=correo).exists():
        raise ValidationError("El correo ya está registrado.")

    validate_password(password)

    try:
        usuario = Usuario.objects.create_user(
            correo=correo,
            usuario=usuario,
            password=password
        )
        return usuario

    except IntegrityError:
        raise ValidationError("Error al registrar usuario.")