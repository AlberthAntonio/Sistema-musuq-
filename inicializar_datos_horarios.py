# inicializar_datos_horarios.py (EN LA RAÍZ, junto a main.py)

from app.database import init_db, get_session
from app.models.curso_model import Curso
from app.models.docente_model import Docente

def poblar_datos_ejemplo():
    """Crea datos de ejemplo para el sistema de horarios"""
    
    print("🔄 Inicializando base de datos...")
    init_db()
    
    session = get_session()
    
    # ============================
    # CURSOS (si no existen)
    # ============================
    count_cursos = session.query(Curso).count()
    print(f"📚 Cursos existentes: {count_cursos}")
    
    if count_cursos == 0:
        print("   Creando cursos de ejemplo...")
        cursos = [
            'MATEMÁTICA', 'COMUNICACIÓN', 'FÍSICA', 'QUÍMICA',
            'INGLÉS', 'EDUCACIÓN FÍSICA', 'ARTE', 'RELIGIÓN',
            'HISTORIA', 'BIOLOGÍA'
        ]
        
        for nombre in cursos:
            session.add(Curso(nombre=nombre))
        
        session.commit()
        print(f"   ✅ {len(cursos)} cursos creados")
    else:
        print("   ℹ️  Cursos ya existen, saltando...")
    
    # ============================
    # DOCENTES (si no existen)
    # ============================
    count_docentes = session.query(Docente).count()
    print(f"👨‍🏫 Docentes existentes: {count_docentes}")
    
    if count_docentes == 0:
        print("   Creando docentes de ejemplo...")
        docentes = [
            ('Juan', 'Pérez López', '12345678', '987654321'),
            ('María', 'López García', '23456789', '987654322'),
            ('Carlos', 'Torres Ruiz', '34567890', '987654323'),
            ('Ana', 'Ramos Silva', '45678901', '987654324'),
            ('Luis', 'García Mendoza', '56789012', '987654325'),
        ]
        
        for nombres, apellidos, dni, celular in docentes:
            session.add(Docente(
                nombres=nombres,
                apellidos=apellidos,
                dni=dni,
                celular=celular
            ))
        
        session.commit()
        print(f"   ✅ {len(docentes)} docentes creados")
    else:
        print("   ℹ️  Docentes ya existen, saltando...")
    
    session.close()
    print("\n" + "="*50)
    print("✅ INICIALIZACIÓN COMPLETADA")
    print("="*50)
    print("Ahora puedes usar el módulo de Horarios")

if __name__ == '__main__':
    try:
        poblar_datos_ejemplo()
    except Exception as e:
        print(f"\n❌ ERROR: {e}")
        import traceback
        traceback.print_exc()
