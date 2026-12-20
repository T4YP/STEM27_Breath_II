# 🌬️ BREATHE - Mars Colony 2057

Sistema de gamificación educativa para 3º ESO. Los estudiantes ganan puntos de oxígeno completando tareas en Física y Química, Biología, Matemáticas, Tecnología e Inglés.

---

## 🚀 Inicio Rápido

### 1. Generar Códigos
```bash
python generar_codigos.py
```
Genera 1026 códigos únicos en `codigos_firebase_XXXXXXXX.json` y archivos TXT por asignatura.

### 2. Subir a Firebase
```bash
python resetear_firebase.py     # opción 1 (completo) al empezar el curso
```
No importes el JSON a mano en la consola: borraría las claves de profesores y la administradora principal.

### 3. Abrir Interfaces
- **Alumnos:** `index.html`
- **Pantalla:** `pantalla_normalizada.html`
- **Profesorado:** `panel.html`

### 4. Distribuir Códigos
Lo normal es que cada profesor vea sus códigos en `panel.html`. Los archivos de `codigos_por_asignatura/` sirven como copia en papel.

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

**Clases:** 3º ESO A, B, C, D, E, F (curso 2026-27)  
**Equipos:** A = 6 | B = 6 | C = 7 | D = 7 | E = 5 | F = 7 (38 en total)  
**Total:** 1026 códigos (38 equipos × 9 actividades × 3 niveles)

---

## 👩‍🏫 Panel del profesorado (`panel.html`)

Una sola página con dos funciones (manuales con capturas en [`docs/manuales/`](docs/manuales/)):
- **Como Profesor**: cada profesor entra con su clave, elige una de sus clases, la materia y la práctica, y ve sus equipos. Al pulsar 1, 2 o 3 puntos aparece el código. Las prácticas ya canjeadas salen en rojo y no se pueden volver a calificar.
- **Como Administrador**: generar las 50 claves (10 por materia), poner a cada clave su nombre y sus **clases**, imprimir la lista, y en "Corregir calificaciones" cambiar o anular notas ya canjeadas (los puntos de la clase se ajustan solos). Ahí no se califica: los códigos se dan desde Como Profesor.

Una **clase** de un profesor tiene nombre, materias y equipos: un grupo entero o un desdoble con equipos de uno o varios grupos (por ejemplo 3º A equipos 1-3 + 3º B equipos 4-6).

Permisos:
- **Administradora principal**: entra con su cuenta de Google (nodo `admins`). Es la única que puede dar o quitar el permiso de administrador a una clave.
- **Profesores administradores**: entran con su clave; pueden hacer todo lo de administración salvo repartir permisos. Si además tienen clases, ven las pestañas Como Profesor y Como Administrador.
- **Profesores**: solo la parte de calificar, sin pestañas.

Arriba se ve el nombre y, junto a Salir, el papel (Profesor, Administrador o Administradora principal).

Al entrar con una clave, la página abre una sesión anónima de Firebase ligada a esa clave (`sessions/{uid}`), y las reglas de `database.rules.json` comprueban los permisos en el servidor.
Configuración común: `js/breathe-config.js`.

**Puesta en marcha (una vez):**
1. Firebase → Authentication → Método de inicio de sesión: activar **Google** y **Anónimo**. En *Configuración → Dominios autorizados* debe estar el dominio de la web (`t4yp.github.io`).
2. Realtime Database → Reglas: pegar `database.rules.json` y publicar.
3. Abrir `panel.html` y pulsar "Administradora principal: entrar con Google". La página mostrará tu UID: en Realtime Database → Datos crea `admins` → `<tu UID>` = `true` y vuelve a entrar.
4. Pulsar "Generar las claves" y editar cada clave (nombre y clases).

`resetear_firebase.py` ofrece dos reseteos (los dos hacen antes una copia de seguridad):
- **Completo (nuevo curso):** borra códigos, puntos, calificaciones y todas las claves de profesores con sus asignaciones y permisos, y sube los códigos nuevos. Solo se conserva la administradora principal (cuenta de Google).
- **Parcial (pruebas):** borra solo las correcciones (calificaciones, puntos y códigos usados); los códigos vuelven a valer y se conservan profesores, equipos y todo lo demás.

---

## 📐 Sistema de Normalización

**Problema:** Clases con diferente número de equipos (5, 6 o 7)  
**Solución:** Multiplicador automático = 7 / equipos (C, D, F × 1.0 | A, B × 1.167 | E × 1.4)  
**Resultado:** Todas las clases pueden alcanzar 189 puntos (7 equipos × 27 puntos). El tanque de la pantalla está al 100 % con 170 puntos.

---

## 🔄 Resetear

```bash
python resetear_firebase.py
```
Vuelve todo a 0 con códigos frescos.

---

## 🔒 Reglas Firebase

Las reglas están en [`database.rules.json`](database.rules.json): cópialas en Realtime Database → Reglas y publica.
Impiden reutilizar códigos, calificar dos veces una práctica y que un profesor sin permiso lea las claves o cambie notas.
Los códigos siguen siendo legibles a propósito.

---

## 📚 Documentación Completa

- **GUIA_FIREBASE_COMPLETA.md** - Configuración de Firebase
- **MANUAL_PROFESORES.md** - Para profesores participantes

---

**IES Diego Velázquez - Torrelodones, Madrid**
