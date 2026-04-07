from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.core.exceptions import ValidationError
from usuarios.services import registrar_usuario
from .serializers import RegistroSerializer
//hola
class RegistroUsuarioAPIView(APIView):

    def post(self, request):
        serializer = RegistroSerializer(data=request.data)

        if serializer.is_valid():
            try:
                usuario = registrar_usuario(**serializer.validated_data)

                return Response(
                    {"mensaje": "Usuario registrado correctamente."},
                    status=status.HTTP_201_CREATED
                )

            except ValidationError as e:
                return Response(
                    {"error": str(e)},
                    status=status.HTTP_400_BAD_REQUEST
                )

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
