#!/usr/bin/env python3
"""
🚀 GENERADOR DE ASISTENCIAS - Arquitectura FINAL
- Alumnos.horario = MATUTINO/VESPERTINO/DOBLE HORARIO
- Asistencias.turno = MAÑANA/TARDE
"""

import random
import sqlite3
from datetime import date, timedelta, time

DB_PATH = "asistencia.db"

def poblar_asistencias():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    try:
        # 1. Verificar que 'horario' existe
        cursor.execute("PRAGMA table_info(alumnos)")
        if 'horario' not in [col[1] for col in cursor.fetchall()]:
            print("❌ ERROR: Campo 'horario' no existe. Ejecute migracion_final.py")
            return
        
        # 2. Estadísticas
        cursor.execute("SELECT horario, COUNT(*) FROM alumnos GROUP BY horario")
        print("\n📊 Alumnos por horario:")
        total_alumnos = 0
        for horario, count in cursor.fetchall():
            print(f"   {horario}: {count}")
            total_alumnos += count
        
        if total_alumnos == 0:
            print("❌ No hay alumnos")
            return
        
        # 3. Limpiar asistencias existentes?
        cursor.execute("SELECT COUNT(*) FROM asistencias")
        count = cursor.fetchone()[0]
        if count > 0:
            resp = input(f"⚠️ Hay {count} asistencias. Limpiar? (s/N): ").lower()
            if resp == 's':
                cursor.execute("DELETE FROM asistencias")
                conn.commit()
                print("✅ Limpiado")
        
        # 4. Generar asistencias
        fecha_fin = date.today()
        fecha_inicio = fecha_fin - timedelta(weeks=20)
        total_registros = 0
        
        dia_actual = fecha_inicio
        while dia_actual <= fecha_fin:
            if dia_actual.weekday() >= 5:  # Fin de semana
                dia_actual += timedelta(days=1)
                continue
            
            print(f"📅 {dia_actual.strftime('%d/%m/%Y')}", end=" ")
            
            # Obtener alumnos
            cursor.execute("SELECT id, horario FROM alumnos")
            alumnos = cursor.fetchall()
            
            registros_dia = []
            for alumno_id, horario_raw in alumnos:
                horario = horario_raw.strip().upper()
                
                # FALTA (10%)
                if random.random() < 0.10:
                    turno = "MAÑANA" if "MATUTINO" in horario else "TARDE"
                    registros_dia.append((
                        alumno_id, dia_actual, "00:00:00", "INASISTENCIA", turno, 0
                    ))
                else:
                    # ASISTIÓ
                    # Determinar turno según horario
                    if "DOBLE" in horario:
                        turno = random.choice(["MAÑANA", "TARDE"])
                    elif "MATUTINO" in horario:
                        turno = "MAÑANA"
                    else:  # VESPERTINO
                        turno = "TARDE"
                    
                    # Generar hora realista
                    if turno == "MAÑANA":
                        h = random.randint(6, 9)
                        m = random.randint(0, 59)
                    else:
                        h = random.randint(13, 18)
                        m = random.randint(0, 59)
                    
                    hora_str = f"{h:02d}:{m:02d}:{random.randint(0,59):02d}"
                    estado = "PUNTUAL" if m < 15 else "TARDANZA"
                    
                    registros_dia.append((
                        alumno_id, dia_actual, hora_str, estado, turno, 0
                    ))
            
            # Insertar lote
            cursor.executemany("""
                INSERT INTO asistencias 
                (alumno_id, fecha, hora, estado, turno, alerta_turno)
                VALUES (?, ?, ?, ?, ?, ?)
            """, registros_dia)
            conn.commit()
            total_registros += len(registros_dia)
            print(f"✅ {len(registros_dia)}")
            
            dia_actual += timedelta(days=1)
        
        print(f"\n🎉 ¡{total_registros:,} asistencias generadas!")
        print("💡 Verifique: SELECT COUNT(*) FROM asistencias;")
        print("   SELECT horario, COUNT(*) FROM alumnos GROUP BY horario;")
    
    finally:
        conn.close()

if __name__ == "__main__":
    print("🎓 Generador de Asistencias - Arquitectura FINAL")
    poblar_asistencias()
