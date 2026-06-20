from rest_framework import serializers
from .models import *
from rest_framework.exceptions import ValidationError
        
class valorReferenciaSerializer(serializers.ModelSerializer):
    class Meta:
        model = ValorReferencia
        fields = ['idValor','edadMinima','edadMaxima','sexo','valorMaximo','valorMinimo']
        
    def create(self, validated_data):
        return ValorReferencia.objects.create(**validated_data)
    
    def validate(self, attrs):
        edadminima = attrs.get('edadMinima')
        edadmaxima = attrs.get('edadMaxima')
        genero = attrs.get('sexo')
        valorminimo = attrs.get('valorMinimo')
        valormaximo = attrs.get('valorMaximo')
        
        if (ValorReferencia.objects.all().filter(edadMinima=edadminima, edadMaxima=edadmaxima, sexo=genero, valorMinimo=valorminimo, valorMaximo=valormaximo).exists()):
            raise ValidationError({'error': "este elemento ya fue agregado previamente"})
        
        return attrs
    
class unidadMedidaSerializer(serializers.ModelSerializer):
    class Meta:
        model = UnidadMedida
        fields = ['idUnidad', 'nombre','magnitud']
        
    def create(self, validated_data):
        return UnidadMedida.objects.create(**validated_data)
    
class parametroSerializer(serializers.ModelSerializer):
    class Meta:
        model = Parametro
        fields = ['idParametro','nombreParametro','unidad','valorReferencia']
    
    def create(self, validated_data):
        return super().create(validated_data)
    
class parametroExamenSerializer(serializers.ModelSerializer):
    class Meta:
        model = ParametroExamen
        fields = ['idParametroExamen','parametro','tipoExamen']
    
    def create(self, validated_data):
        return super().create(validated_data)
    
class tipoExamenSerializer(serializers.ModelSerializer):
    class Meta:
        model = TipoExamen
        fields = ['idTipo','nombre','patologia','costo']
        
    def create(self, validated_data):
        return super().create(validated_data)
    
class examenSerializer(serializers.ModelSerializer):
    class Meta: 
        model = Examen
        fields = ['idExamen','fecha','fechaEntrega','estado','nombreResponsable','tipoExamen','laboratorio','paciente']
        
    def create(self, validated_data):
        return super().create(validated_data)
    
class resultadoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Resultado
        fields = ['idResultado', 'valor', 'examen', 'parametro']
        
        
class PacienteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Paciente
        fields = ['idPaciente','nombre','sexo','fechaNacimiento','correoElectronico','dui', 'apellido','apellidoMaterno']
        
    def create(self, validated_data):
        return super().create(validated_data)
    
class establishmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Laboratorio
        fields = ['id','name','address','phone_number','economic_activity','mail', 'tax_added', 'currencyName', 'legalIdentifier', 'taxIdentifier']
        
        def create(self, validated_data):
            return Laboratorio.objects.create(**validated_data)
    