import random
import sys
from datetime import date, timedelta
from sqlalchemy.exc import IntegrityError

# --- IMPORTACIONES DEL PROYECTO ---
# Aseguramos que Python encuentre la carpeta 'app'
try:
    from app.database import SessionLocal, init_db
    from app.models.alumno_model import Alumno
except ImportError as e:
    print("❌ Error de importación: Asegúrate de guardar este archivo en la raíz del proyecto.")
    print(f"Detalle: {e}")
    sys.exit(1)

# --- DATOS DE EJEMPLO ---
NOMBRES = [
    "JUAN", "MARÍA", "PEDRO", "ANA", "LUIS", "ELENA", "CARLOS", "LUCIA", "JORGE", "SOFÍA",
    "MIGUEL", "PAULA", "DAVID", "VALERIA", "FERNANDO", "DIANA", "RICARDO", "CARMEN", "DANIEL", "NATALIA",
    "GABRIEL", "DANIELA", "ALEJANDRO", "MARTINA", "MANUEL", "SARA", "PABLO", "JULIA", "LUCAS", "ANDREA",
    "SUSAN"
]

APELLIDOS = [
    "GARCIA", "RODRIGUEZ", "GONZÁLEZ", "FERNÁNDEZ", "LÓPEZ", "MARTÍNEZ", "SÁNCHEZ", "PÉREZ", "GÓMEZ", "DÍAZ",
    "HERNÁNDEZ", "RUIZ", "FLORES", "ÁLVAREZ", "TORRES", "ROJAS", "VARGAS", "MUÑOZ", "CASTILLO", "ROMERO",
    "ALVARADO", "CABRERA", "MORALES", "PEÑA", "DELGADO", "CASTRO", "ORTIZ", "CHAVEZ", "RIOS", "SILVA"
]

CARRERAS = [
    "INGENIERÍA CIVIL", "ARQUITECTURA", "ENFERMERIA", "EDUCACIÓN", "DERECHO", "ADMINISTRACIÓN", "PSICOLOGÍA", "MEDICINA",
    "ECONOMÍA", "COMUNICACIÓN", "SISTEMAS", "MATEMÁTICAS", "CIENCIAS", "HISTORIA", "FÍSICA", "BIOLOGÍA", "GEOGRÁFICA",
    "CIENCIAS SOCIALES", "INGLÉS", "EDUCACIÓN FÍSICA", "ARTE", "RELIGIÓN", "HISTORIA", "BIOLOGÍA", "QUÍMICA", "FARMACIA", "VETERINARIA", "TOURISMOS"
]

GRUPOS = ["A", "B", "C", "D"]
HORARIOS = ["MATUTINO", "VESPERTINO", "DOBLE HORARIO"]
TURNOS = ["MAÑANA", "TARDE"]
MODALIDADES = ["ORDINARIO", "PRIMERA OPCION", "COLEGIO", "REFORZAMIENTO"]

# --- FUNCIONES AUXILIARES ---

def generar_dni():
    """Genera un DNI aleatorio de 8 dígitos."""
    return "".join([str(random.randint(0, 9)) for _ in range(8)])

def generar_fecha_nacimiento():
    """Genera una fecha de nacimiento para alguien entre 17 y 25 años."""
    edad_dias = random.randint(17 * 365, 25 * 365)
    return date.today() - timedelta(days=edad_dias)

def generar_codigo(anio="25", indice=1):
    """Genera un código tipo POA250001."""
    return f"{anio}POA{str(indice).zfill(5)}"

# --- PROCESO PRINCIPAL ---

def poblar_alumnos(cantidad=200):
    print(f"🔄 Iniciando generación de {cantidad} alumnos...")
    
    session = SessionLocal()
    contador = 0
    intentos = 0
    
    # Obtenemos el último ID o empezamos de 1 para el código de matrícula
    ultimo_alumno = session.query(Alumno).order_by(Alumno.id.desc()).first()
    indice_matricula = (ultimo_alumno.id + 1) if ultimo_alumno else 1

    while contador < cantidad:
        intentos += 1
        
        # 1. Crear datos aleatorios
        nombre = random.choice(NOMBRES)
        ape_pat = random.choice(APELLIDOS)
        ape_mat = random.choice(APELLIDOS)
        
        # Evitar apellidos repetidos (opcional, por estética)
        while ape_mat == ape_pat:
            ape_mat = random.choice(APELLIDOS)

        dni_generado = generar_dni()
        codigo_generado = generar_codigo(indice=indice_matricula)
        
        # Padre ficticio
        nombre_padre = f"{random.choice(NOMBRES)} {ape_pat}" # Asume apellido del padre
        celular = f"9{random.randint(10000000, 99999999)}"

        nuevo_alumno = Alumno(
            codigo_matricula=codigo_generado,
            dni=dni_generado,
            nombres=nombre,
            apell_paterno=ape_pat,
            apell_materno=ape_mat,
            fecha_nacimiento=generar_fecha_nacimiento(),
            grupo=random.choice(GRUPOS),
            carrera=random.choice(CARRERAS),
            modalidad=random.choice(MODALIDADES),
            horario=random.choice(HORARIOS),
            nombre_padre_completo=nombre_padre,
            celular_padre_1=celular,
            celular_padre_2=celular,
            descripcion="Alumno generado automáticamente",
            costo_matricula=random.choice([350.0, 400.0, 500.0])
        )

        try:
            session.add(nuevo_alumno)
            session.commit()
            
            contador += 1
            indice_matricula += 1
            
            # Barra de progreso simple
            if contador % 20 == 0:
                print(f"   ✅ {contador} alumnos registrados...")
                
        except IntegrityError:
            session.rollback()
            # Si falla por DNI duplicado, simplemente lo intentamos de nuevo en el siguiente ciclo
            print(f"   ⚠️ DNI {dni_generado} duplicado, reintentando...")
            continue
        except Exception as e:
            session.rollback()
            print(f"   ❌ Error inesperado: {e}")
            break

    session.close()
    print(f"\n🎉 ¡Proceso terminado! Se registraron {contador} alumnos en la base de datos.")

if __name__ == "__main__":
    # Aseguramos que las tablas existan antes de insertar
    init_db() 
    poblar_alumnos(500)