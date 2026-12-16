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
