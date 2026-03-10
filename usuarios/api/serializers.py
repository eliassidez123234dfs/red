from rest_framework import serializers
# convertir una instancia de un modelo especifico y la convierte en una estructura de json 
# para ser retornada a traves de un response

# esto es muy importante para utilizar algunas caracteristicas de rest_framework 

class RegistroSerializer(serializers.Serializer):
    """ Puede depender o no de un modelo """
    # El serializador tiene los mismos campos que los modelos
    usuario = serializers.CharField(max_length=150)
    correo = serializers.EmailField()
    password = serializers.CharField(write_only=True)
