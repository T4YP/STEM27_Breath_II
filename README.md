# 🌬️ BREATHE - Mars Colony 2057

Sistema de gamificación educativa para 3º ESO. Los estudiantes ganan puntos de oxígeno completando tareas en Física y Química, Biología, Matemáticas, Tecnología e Inglés.

---

## 🚀 Inicio Rápido

### 1. Generar Códigos
```bash
python generar_codigos.py
```
Genera 837 códigos únicos en `codigos_firebase_XXXXXXXX.json` y archivos TXT por asignatura.

### 2. Subir a Firebase
```bash
python subir_firebase.py
```
O importar manualmente: Firebase Console → Realtime Database → Importar JSON

### 3. Abrir Interfaces
- **Alumnos:** `index.html`
- **Pantalla:** `pantalla_normalizada.html`

### 4. Distribuir Códigos
Entregar archivos de `codigos_por_asignatura/` a cada profesor.

---

## 📂 Estructura

```
📄 index.html              → Interfaz alumnos
📄 pantalla_normalizada.html  → Visualización
🐍 generar_codigos.py               → Genera códigos
🐍 subir_firebase.py                → Sube a Firebase
🐍 resetear_firebase.py             → Resetea todo
📂 codigos_por_asignatura/          → 24 archivos para profesores
📊 codigos_firebase_XXXXXXXX.json   → Para importar a Firebase
```

---

## 🎓 Distribución de Actividades

| Asignatura | Actividades |
|------------|-------------|
| Física y Química | 2 (F1, F2) |
| Biología | 2 (B1, B2) |
| Matemáticas | 2 (M1, M2) |
| Tecnología | 2 (T1, T2) |
| Inglés | 1 (I1) |

**Clases:** 3º ESO A, B, C, D, E (curso 2026-27)  
**Equipos:** A = 6 | B = 6 | C = 7 | D = 7 | E = 5 (31 en total)  
**Total:** 837 códigos (31 equipos × 9 actividades × 3 niveles)

---

## 👩‍🏫 Páginas de profesores y administración

- **`profesores.html`**: cada profesor entra con su clave, elige grupo, materia y práctica, y ve la lista de equipos. Al pulsar 1, 2 o 3 puntos aparece el código que debe dar. Las prácticas ya canjeadas salen en rojo y no se pueden volver a calificar.
- **`admin.html`**: el administrador entra con su cuenta de Google. Genera las 50 claves (10 por materia), asigna a cada una nombre, materias y grupos, imprime la lista, y puede cambiar la nota de una práctica o reactivarla (los puntos de la clase se ajustan solos).
- Al canjear un código, la práctica queda calificada para ese equipo (`graded/{clase}/{grupo}/{actividad}`) y los otros códigos de esa práctica dejan de valer.
- Configuración común (Firebase, clases, equipos, materias): `js/breathe-config.js`. Reglas de la base de datos: `database.rules.json`.

**Puesta en marcha (una vez):**
1. Firebase → Authentication → Comenzar → habilitar el proveedor **Google**. En *Configuración → Dominios autorizados* añade el dominio donde está publicada la web.
2. Realtime Database → Reglas: pegar `database.rules.json` y publicar.
3. Abrir `admin.html` y entrar con Google. La página mostrará tu UID: en Realtime Database → Datos crea `admins` → `<tu UID>` = `true` y recarga.
4. Pulsar "Generar las claves", rellenar nombre, materias y grupos, y "Guardar y confirmar".

`resetear_firebase.py` ofrece dos reseteos (los dos hacen antes una copia de seguridad):
- **Completo (nuevo curso):** borra códigos, puntos, calificaciones y todas las claves de profesores con sus asignaciones, y sube los códigos nuevos. Solo se conservan los administradores.
- **Parcial (pruebas):** borra solo las correcciones (calificaciones, puntos y códigos usados); los códigos vuelven a valer y se conservan profesores, equipos y todo lo demás.

---

## 📐 Sistema de Normalización

**Problema:** Clases con diferente número de equipos (5, 6 o 7)  
**Solución:** Multiplicador automático = 7 / equipos (C, D × 1.0 | A, B × 1.167 | E × 1.4)  
**Resultado:** Todas las clases pueden alcanzar 189 puntos (7 equipos × 27 puntos). El tanque de la pantalla está al 100 % con 170 puntos.

---

## 🔄 Resetear

```bash
python resetear_firebase.py
```
Vuelve todo a 0 con códigos frescos.

---

## 🔒 Reglas Firebase

```json
{
  "rules": {
    ".read": true,
    "validCodes": {
      "$code": {
        "usado": {
          ".write": "!data.exists() || data.val() === false"
        }
      }
    },
    "courses": {
      ".write": true
    },
    "usedCodes": {
      ".write": true
    }
  }
}
```

Impide reutilizar códigos ya usados.

---

## 📚 Documentación Completa

- **GUIA_FIREBASE_COMPLETA.md** - Configuración de Firebase
- **MANUAL_PROFESORES.md** - Para profesores participantes

---

**IES Diego Velázquez - Torrelodones, Madrid**
