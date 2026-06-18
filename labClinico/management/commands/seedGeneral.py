import random
from datetime import datetime, timedelta
from django.core.management.base import BaseCommand
from labClinico.models import (
    Examen, Laboratorio, Paciente, Parametro, Recepcionista, Resultado, 
    TipoExamen, UnidadMedida, ValorReferencia, ParametroExamen
)

class Command(BaseCommand):
    help = 'Llenado de datos de prueba'
    
    def handle(self, *args, **kwargs):
        self.stdout.write("Iniciando seed de datos...")
        # 1. Crear Unidades de Medida
        self.stdout.write("Creando unidades de medida...")
        unidades = []
        unidades_data = [
            {"nombre": "mg/dL", "magnitud": "Concentración"},
            {"nombre": "g/dL", "magnitud": "Concentración"},
            {"nombre": "mmol/L", "magnitud": "Concentración"},
            {"nombre": "µIU/mL", "magnitud": "Unidades Internacionales"},
            {"nombre": "mEq/L", "magnitud": "Equivalentes"},
            {"nombre": "U/L", "magnitud": "Actividad Enzimática"},
            {"nombre": "%", "magnitud": "Porcentaje"},
            {"nombre": "seg", "magnitud": "Tiempo"},
            {"nombre": "células/µL", "magnitud": "Conteo Celular"},
            {"nombre": "fL", "magnitud": "Volumen"},
        ]
        
        for unidad_data in unidades_data:
            unidad, _ = UnidadMedida.objects.get_or_create(**unidad_data)
            unidades.append(unidad)
        
        # 2. Crear Valores de Referencia
        self.stdout.write("Creando valores de referencia...")
        valores_referencia = []
        valores_ref_data = [
            # Glucosa
            {"edadMinima": 0, "edadMaxima": 12, "sexo": "M", "valorMinimo": 60, "valorMaximo": 100},
            {"edadMinima": 0, "edadMaxima": 12, "sexo": "F", "valorMinimo": 60, "valorMaximo": 100},
            {"edadMinima": 13, "edadMaxima": 100, "sexo": "M", "valorMinimo": 70, "valorMaximo": 110},
            {"edadMinima": 13, "edadMaxima": 100, "sexo": "F", "valorMinimo": 70, "valorMaximo": 110},
            # Colesterol
            {"edadMinima": 0, "edadMaxima": 12, "sexo": "M", "valorMinimo": 125, "valorMaximo": 200},
            {"edadMinima": 0, "edadMaxima": 12, "sexo": "F", "valorMinimo": 125, "valorMaximo": 200},
            {"edadMinima": 13, "edadMaxima": 100, "sexo": "M", "valorMinimo": 125, "valorMaximo": 200},
            {"edadMinima": 13, "edadMaxima": 100, "sexo": "F", "valorMinimo": 125, "valorMaximo": 200},
            # Hemoglobina
            {"edadMinima": 0, "edadMaxima": 5, "sexo": "M", "valorMinimo": 11, "valorMaximo": 14},
            {"edadMinima": 0, "edadMaxima": 5, "sexo": "F", "valorMinimo": 11, "valorMaximo": 14},
            {"edadMinima": 6, "edadMaxima": 100, "sexo": "M", "valorMinimo": 13, "valorMaximo": 16},
            {"edadMinima": 6, "edadMaxima": 100, "sexo": "F", "valorMinimo": 12, "valorMaximo": 15},
        ]
        
        for valor_data in valores_ref_data:
            valor, _ = ValorReferencia.objects.get_or_create(**valor_data)
            valores_referencia.append(valor)
        
        # 3. Crear Parámetros
        self.stdout.write("Creando parámetros...")
        parametros = []
        parametros_data = [
            {"nombreParametro": "Glucosa", "unidad": unidades[0], "valorReferencia": valores_referencia[0]},
            {"nombreParametro": "Colesterol Total", "unidad": unidades[0], "valorReferencia": valores_referencia[4]},
            {"nombreParametro": "Triglicéridos", "unidad": unidades[0], "valorReferencia": None},
            {"nombreParametro": "Hemoglobina", "unidad": unidades[1], "valorReferencia": valores_referencia[8]},
            {"nombreParametro": "Hematocrito", "unidad": unidades[6], "valorReferencia": None},
            {"nombreParametro": "TSH", "unidad": unidades[3], "valorReferencia": None},
            {"nombreParametro": "Proteína Total", "unidad": unidades[1], "valorReferencia": None},
            {"nombreParametro": "Albúmina", "unidad": unidades[1], "valorReferencia": None},
            {"nombreParametro": "AST", "unidad": unidades[7], "valorReferencia": None},
            {"nombreParametro": "ALT", "unidad": unidades[7], "valorReferencia": None},
        ]
        
        for param_data in parametros_data:
            parametro, _ = Parametro.objects.get_or_create(**param_data)
            parametros.append(parametro)
        
        # 4. Crear Tipos de Examen
        self.stdout.write("Creando tipos de examen...")
        tipos_examen = []
        tipos_data = [
            {"nombre": "Hemograma Completo", "patologia": "Patologia 1", "costo": 15.00},
            {"nombre": "Panel de Bioquímica", "patologia": "Patologia 2", "costo": 25.00},
            {"nombre": "Perfil Lipídico", "patologia": "Patologia 3", "costo": 18.50},
            {"nombre": "Panel Hepático", "patologia": "Patologia 4", "costo": 22.00},
            {"nombre": "Pruebas Tiroideas", "patologia": "Patologia 5", "costo": 20.00},
            {"nombre": "Proteínas Plasmáticas", "patologia": "Patologia 6", "costo": 16.75},
        ]
        
        for tipo_data in tipos_data:
            tipo, _ = TipoExamen.objects.get_or_create(**tipo_data)
            tipos_examen.append(tipo)
        
        # 5. Crear relaciones ParametroExamen
        self.stdout.write("Creando relaciones parámetro-examen...")
        relaciones = [
            (tipos_examen[0], [parametros[3], parametros[4]]),  # Hemograma -> Hemoglobina, Hematocrito
            (tipos_examen[1], [parametros[0], parametros[6], parametros[7], parametros[8], parametros[9]]),  # Panel Bioquímica
            (tipos_examen[2], [parametros[1], parametros[2]]),  # Perfil Lipídico
            (tipos_examen[3], [parametros[8], parametros[9], parametros[6]]),  # Panel Hepático
            (tipos_examen[4], [parametros[5]]),  # Pruebas Tiroideas
            (tipos_examen[5], [parametros[6], parametros[7]]),  # Proteínas
        ]
        
        for tipo, params in relaciones:
            for parametro in params:
                ParametroExamen.objects.get_or_create(tipoExamen=tipo, parametro=parametro)
        
        # 6. Crear Laboratorio
        self.stdout.write("Creando laboratorio...")
        laboratorio = Laboratorio.objects.get_or_create(
            nombre="Laboratorio Clínico Central",
            correoElectronico="info@labcentral.com.sv",
            ciudad="San Salvador",
            urbanizacion="Zona Rosa",
            referencia="Frente al Hospital",
        )[0]
        
        # 7. Crear Pacientes
        self.stdout.write("Creando pacientes...")
        nombres = ["Carlos", "María", "Juan", "Ana", "Roberto", "Elena", "Miguel", "Rosa", "Fernando", "Patricia"]
        apellidos = ["González", "López", "Martínez", "García", "Rodríguez", "Pérez", "Flores", "Reyes", "Morales", "Sánchez"]
        
        pacientes = []
        for i in range(15):
            nombre = random.choice(nombres)
            apellido1 = random.choice(apellidos)
            apellido2 = random.choice(apellidos)
            fecha_nac = datetime.now() - timedelta(days=random.randint(365*5, 365*80))
            dui = f"{random.randint(100000, 999999)}-{random.randint(1, 9)}"
            
            paciente, _ = Paciente.objects.get_or_create(
                nombre=nombre,
                apellido=apellido1,
                apellidoMaterno=apellido2,
                sexo=random.choice(["Masculino", "Femenino"]),
                fechaNacimiento=fecha_nac.date(),
                dui=dui,
                correoElectronico=f"{nombre.lower()}.{apellido1.lower()}@email.com",
            )
            pacientes.append(paciente)
        
        # 8. Crear Recepcionistas
        self.stdout.write("Creando recepcionistas...")
        recepcionistas = []
        for i in range(3):
            recepcionista, _ = Recepcionista.objects.get_or_create(
                nombre=f"Recepcionista {i+1}",
                correo=f"recepcionista{i+1}@labcentral.com.sv",
                nombreUsuario=f"usuario{i+1}",
                contrasenya=f"pass{i+1}123"
            )
            recepcionistas.append(recepcionista)
        
        # 9. Crear Exámenes
        self.stdout.write("Creando exámenes...")
        examenes = []
        estados = ["Pendiente", "En Proceso", "Completado", "Entregado"]
        responsables = ["Dr. Santos", "Dra. Moreno", "Tec. López", "Dr. Reyes"]
        
        for i in range(20):
            fecha_examen = datetime.now() - timedelta(days=random.randint(1, 30))
            fecha_entrega = fecha_examen + timedelta(days=random.randint(1, 5))
            
            examen, _ = Examen.objects.get_or_create(
                fecha=fecha_examen.date(),
                fechaEntrega=fecha_entrega.date(),
                estado=random.choice(estados),
                nombreResponsable=random.choice(responsables),
                tipoExamen=random.choice(tipos_examen),
                laboratorio=laboratorio,
                paciente=random.choice(pacientes),
            )
            examenes.append(examen)
        
        # 10. Crear Resultados
        self.stdout.write("Creando resultados...")
        for examen in examenes:
            parametros_examen = ParametroExamen.objects.filter(tipoExamen=examen.tipoExamen)
            
            for param_exam in parametros_examen:
                parametro = param_exam.parametro
                
                # Generar valores realistas según el parámetro
                if "Glucosa" in parametro.nombreParametro:
                    valor = str(random.randint(70, 120))
                elif "Colesterol" in parametro.nombreParametro:
                    valor = str(random.randint(150, 220))
                elif "Triglicéridos" in parametro.nombreParametro:
                    valor = str(random.randint(80, 150))
                elif "Hemoglobina" in parametro.nombreParametro:
                    valor = str(round(random.uniform(12, 16), 1))
                elif "Hematocrito" in parametro.nombreParametro:
                    valor = str(random.randint(36, 46))
                elif "TSH" in parametro.nombreParametro:
                    valor = str(round(random.uniform(0.4, 4.0), 2))
                else:
                    valor = str(random.randint(20, 100))
                
                Resultado.objects.get_or_create(
                    valor=valor,
                    examen=examen,
                    parametro=parametro,
                )
        
        # 11. Crear Perfiles
        # self.stdout.write("Creando perfiles...")
        # titulos_perfil = ["Perfil Lipídico", "Perfil Metabólico", "Perfil Renal", "Perfil Hepático", "Perfil Tiroideo"]
        
        # for paciente in pacientes[:10]:
        #     for titulo in random.sample(titulos_perfil, random.randint(1, 3)):
        #         Perfil.objects.get_or_create(
        #             titulo=titulo,
        #             paciente=paciente,
        #             fechaConstruccion=datetime.now().date(),
        #         )
        self.stdout.write(self.style.SUCCESS('¡Datos de seed completados exitosamente!'))
        
   
