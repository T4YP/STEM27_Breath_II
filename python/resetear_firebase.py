"""
Script para RESETEAR Firebase - BREATHE
=======================================

USO:
python resetear_firebase.py

Al ejecutarlo pregunta qué reseteo quieres hacer:

1. RESETEO COMPLETO (nuevo curso)
   Borra códigos, puntos, calificaciones y TODAS las claves de profesores con sus
   asignaciones y sus permisos de administrador, y sube los códigos nuevos del
   último codigos_firebase_*.json. Solo se conserva la administradora principal
   (cuenta de Google del nodo admins), para poder entrar en panel.html y generar
   las claves nuevas.

2. RESETEO PARCIAL (para pruebas)
   Borra solo las correcciones: calificaciones de las prácticas, puntos de las
   clases y códigos usados. Los códigos vuelven a valer. Se conservan los
   códigos, los profesores (con sus permisos), los equipos y todo lo demás.
"""

import json
import sys

try:
    import firebase_admin
    from firebase_admin import credentials
    from firebase_admin import db
except ImportError:
    print("❌ ERROR: Necesitas instalar firebase-admin")
    print("   Ejecuta: pip install firebase-admin")
    sys.exit(1)

def inicializar_firebase():
    """Inicializa la conexión a Firebase"""
    try:
        # Si ya está inicializado, no hacer nada
        firebase_admin.get_app()
        print("✓ Ya conectado a Firebase")
        return True
    except ValueError:
        # No está inicializado, inicializar ahora
        pass
    
    try:
        cred = credentials.Certificate('firebase-credentials.json')
        firebase_admin.initialize_app(cred, {
            'databaseURL': 'https://stem27-breath-ii-default-rtdb.firebaseio.com'
        })
        print("✓ Conexión a Firebase establecida")
        return True
    except FileNotFoundError:
        print("❌ ERROR: No se encuentra 'firebase-credentials.json'")
        print("\nNecesitas las credenciales de Firebase.")
        print("Lee SOLUCION_FIREBASE.md para obtenerlas.")
        return False
    except Exception as e:
        print(f"❌ ERROR al conectar: {e}")
        return False

def hacer_backup():
    """Crea un backup antes de borrar"""
    print("\n📦 Creando backup de seguridad...")
    try:
        ref = db.reference('/')
        data = ref.get()
        
        if data:
            import datetime
            timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f'backup_firebase_{timestamp}.json'
            
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
            
            print(f"   ✓ Backup guardado en: {filename}")
            return True
        else:
            print("   ℹ️  No hay datos para hacer backup")
            return True
            
    except Exception as e:
        print(f"   ⚠️  No se pudo hacer backup: {e}")
        respuesta = input("   ¿Continuar sin backup? (si/no): ")
        return respuesta.lower() in ['si', 's', 'yes', 'y']

def borrar_todo():
    """Borra todos los datos de Firebase"""
    print("\n🗑️  Borrando todos los datos...")
    try:
        # Se borra todo menos los administradores (admins)
        for nodo in ['validCodes', 'courses', 'usedCodes', 'graded', 'teachers', 'sessions']:
            db.reference(nodo).delete()
        print("   ✓ Borrados códigos, puntos, calificaciones, profesores y sus permisos (se conserva la administradora principal)")
        return True
    except Exception as e:
        print(f"   ❌ ERROR al borrar: {e}")
        return False

def subir_codigos_frescos():
    """Sube códigos frescos sin usar"""
    print("\n⬆️  Subiendo códigos frescos...")
    
    # Buscar archivo JSON más reciente
    import glob
    import os
    
    json_files = glob.glob('codigos_firebase_*.json')
    
    if not json_files:
        print("   ❌ No se encuentra codigos_firebase_*.json")
        print("   Ejecuta 'python generar_codigos.py' primero")
        return False
    
    archivo_json = max(json_files, key=os.path.getctime)
    print(f"   📁 Usando: {archivo_json}")
    
    try:
        with open(archivo_json, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        ref = db.reference('/')
        
        # Subir códigos válidos
        if 'validCodes' in data:
            codes_ref = ref.child('validCodes')
            codes_ref.set(data['validCodes'])
            print(f"   ✓ {len(data['validCodes'])} códigos subidos")
        
        # Inicializar puntos en 0
        courses_data = {
            '3º_ESO_A': 0,
            '3º_ESO_B': 0,
            '3º_ESO_C': 0,
            '3º_ESO_D': 0,
            '3º_ESO_E': 0,
            '3º_ESO_F': 0
        }
        courses_ref = ref.child('courses')
        courses_ref.set(courses_data)
        print("   ✓ Puntos inicializados en 0")
        
        # Lista vacía de códigos usados
        used_codes_ref = ref.child('usedCodes')
        used_codes_ref.set([])
        print("   ✓ Lista de códigos usados limpia")
        
        return True
        
    except Exception as e:
        print(f"   ❌ ERROR: {e}")
        return False

def borrar_correcciones():
    """Reseteo parcial: quita todas las correcciones y deja lo demás"""
    print("\n🧹 Borrando solo las correcciones...")
    try:
        # 1) Calificaciones de las prácticas
        db.reference('graded').delete()
        print("   ✓ Calificaciones de las prácticas borradas")

        # 2) Todos los códigos vuelven a valer (solo se toca el campo 'usado')
        codigos = db.reference('validCodes').get(shallow=True) or {}
        cambios = {f'{codigo}/usado': False for codigo in codigos}
        if cambios:
            db.reference('validCodes').update(cambios)
        print(f"   ✓ {len(cambios)} códigos vuelven a estar sin usar")

        # 3) Puntos de las clases a 0 (se mantienen las clases que haya)
        clases = db.reference('courses').get(shallow=True) or {}
        if clases:
            db.reference('courses').update({clase: 0 for clase in clases})
        print("   ✓ Puntos de las clases a 0")

        # 4) Lista de códigos usados vacía
        db.reference('usedCodes').set([])
        print("   ✓ Lista de códigos usados limpia")
        print("   ✓ Profesores, códigos y equipos se mantienen")
        return True
    except Exception as e:
        print(f"   ❌ ERROR: {e}")
        return False

def verificar():
    """Verifica que todo está correcto"""
    print("\n🔍 Verificando...")
    try:
        ref = db.reference('/')
        data = ref.get()
        
        if data:
            valid_codes = data.get('validCodes', {})
            courses = data.get('courses', {})
            used_codes = data.get('usedCodes', [])
            
            print(f"   ✓ Códigos válidos: {len(valid_codes)}")
            print(f"   ✓ Clases: {len(courses)}")
            print(f"   ✓ Códigos usados: {len(used_codes)}")
            graded = data.get('graded', {})
            n_calif = sum(len(acts) for grupos in graded.values() for acts in grupos.values())
            print(f"   ✓ Prácticas calificadas: {n_calif}")
            print(f"   ✓ Claves de profesor: {len(data.get('teachers', {}))}")
            print(f"   ✓ Profesores administradores: {sum(1 for t in data.get('teachers', {}).values() if t.get('admin'))}")
            print(f"   ✓ Administradora principal (Google): {len(data.get('admins', {}))}")
            
            # Verificar que todos los puntos están en 0
            todos_en_cero = all(puntos == 0 for puntos in courses.values())
            if todos_en_cero:
                print("   ✓ Todos los tanques en 0 puntos")
            else:
                print("   ⚠️  ATENCIÓN: Algunos tanques tienen puntos")
                for clase, puntos in sorted(courses.items()):
                    if puntos != 0:
                        print(f"      {clase}: {puntos} pts")
            
            return True
        else:
            print("   ❌ No hay datos en Firebase")
            return False
            
    except Exception as e:
        print(f"   ❌ ERROR: {e}")
        return False

if __name__ == "__main__":
    print("=" * 70)
    print("RESETEAR FIREBASE - BREATHE")
    print("=" * 70)
    print("\n¿Qué quieres hacer?")
    print("   1. RESETEO COMPLETO (nuevo curso): borra códigos, puntos, calificaciones")
    print("      y TODAS las claves de profesores con sus permisos; sube los códigos nuevos.")
    print("      Se conserva solo la administradora principal (cuenta de Google).")
    print("   2. RESETEO PARCIAL (pruebas): borra solo las correcciones")
    print("      (calificaciones, puntos y códigos usados). Se conservan los códigos,")
    print("      los profesores, los equipos y todo lo demás.")
    print("   3. Salir")

    opcion = input("\nOpción (1-3): ").strip()
    if opcion not in ('1', '2'):
        print("\n❌ Operación cancelada")
        sys.exit(0)

    texto = "COMPLETO" if opcion == '1' else "PARCIAL"
    respuesta = input(f"\n¿Seguro que quieres hacer el reseteo {texto}? (escribe 'SI' para continuar): ")
    if respuesta.strip().upper() != 'SI':
        print("\n❌ Operación cancelada")
        sys.exit(0)

    # Inicializar Firebase
    if not inicializar_firebase():
        sys.exit(1)

    # Copia de seguridad en los dos casos
    if not hacer_backup():
        print("\n❌ No se pudo hacer backup. Abortando.")
        sys.exit(1)

    if opcion == '1':
        if not borrar_todo():
            print("\n❌ No se pudo borrar datos. Abortando.")
            sys.exit(1)
        if not subir_codigos_frescos():
            print("\n❌ No se pudieron subir códigos. Abortando.")
            sys.exit(1)
    else:
        if not borrar_correcciones():
            print("\n❌ No se pudieron borrar las correcciones.")
            sys.exit(1)

    if not verificar():
        print("\n⚠️  Verifica manualmente en Firebase Console")

    print("\n" + "=" * 70)
    print(f"✅ ¡RESETEO {texto} COMPLETADO!")
    print("=" * 70)
    if opcion == '1':
        print("\nTu Firebase ahora tiene:")
        print("  • Códigos frescos sin usar")
        print("  • Todos los puntos en 0 y ninguna práctica calificada")
        print("  • Ninguna clave de profesor: genera las nuevas en panel.html")
    else:
        print("\nTu Firebase ahora tiene:")
        print("  • Los mismos códigos, todos sin usar")
        print("  • Todos los puntos en 0 y ninguna práctica calificada")
        print("  • Los mismos profesores con sus claves y asignaciones")
    print("=" * 70)
