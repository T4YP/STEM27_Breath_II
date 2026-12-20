# 🔄 GUÍA: Resetear la base de datos (curso 2026-27)

Todo se hace con un script. No borres ni importes datos a mano en la consola de Firebase:
"Importar JSON" o borrar la raíz se llevaría también las claves de profesores (`teachers`),
las calificaciones (`graded`) y la administradora principal (`admins`).

## Qué necesitas

- La carpeta `python/` del repositorio.
- `firebase-credentials.json` dentro de esa carpeta (Configuración del proyecto → Cuentas de servicio →
  Generar nueva clave privada). Es secreta: no la subas al repositorio ni la compartas.
- El paquete `firebase-admin` (en Thonny: Herramientas → Gestionar paquetes).

## Cómo se hace

```bash
python resetear_firebase.py
```

El script pregunta qué reseteo quieres, hace una copia de seguridad (`backup_firebase_….json`)
y pide escribir `SI` antes de borrar nada.

| Opción | Cuándo | Borra | Conserva |
|---|---|---|---|
| **1. Completo** | Nuevo curso | Códigos, puntos, códigos usados, calificaciones, claves de profesores con sus clases y permisos, sesiones | Solo la administradora principal (`admins`) |
| **2. Parcial** | Después de las pruebas | Calificaciones, puntos y códigos usados | Códigos (vuelven a valer), profesores, clases, permisos y sesiones |

La opción 1 sube después los códigos del último `codigos_firebase_*.json`. Si han cambiado los grupos,
los equipos o las actividades, ejecuta antes `python generar_codigos.py`.

Al terminar, el script muestra un resumen: códigos, prácticas calificadas, claves de profesor,
administradores por clave y administradora principal.

## Después del reseteo completo

1. Entra en `panel.html` con Google (administradora principal).
2. Pulsa **Generar las claves** y da de alta al profesorado.
3. Imprime y reparte las claves.

## Corregir una sola nota

No hace falta resetear: en el panel, **Como Administrador → Corregir calificaciones**, elige grupo, materia y
práctica y usa **Poner 1/2/3** o **Reactivar**. Los puntos del grupo se ajustan solos.
