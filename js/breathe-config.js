// Configuración común de BREATHE - Mars Colony 2057 (curso 2026-27)
// La usan profesores.html y admin.html. Si cambian las clases, los equipos o
// las actividades, cámbialos aquí y en python/generar_codigos.py.

const firebaseConfig = {
    apiKey: "AIzaSyCjv4YVATgeLQd3EaubNzQ8VjTLQtc9HX8",
    authDomain: "stem27-breath-ii.firebaseapp.com",
    databaseURL: "https://stem27-breath-ii-default-rtdb.firebaseio.com",
    projectId: "stem27-breath-ii",
    storageBucket: "stem27-breath-ii.firebasestorage.app",
    messagingSenderId: "887198232820",
    appId: "1:887198232820:web:854f3e7880b64b576b2ea1"
};

// Equipos de cada clase
const CLASES = {
    '3º ESO A': 6,
    '3º ESO B': 6,
    '3º ESO C': 7,
    '3º ESO D': 7,
    '3º ESO E': 5,
    '3º ESO F': 7
};

// Materias y sus prácticas. "clave" es el prefijo de las claves de profesor.
const MATERIAS = {
    'FyQ': { nombre: 'Física y Química', clave: 'FQ',  actividades: ['F1', 'F2'] },
    'BIO': { nombre: 'Biología',         clave: 'BIO', actividades: ['B1', 'B2'] },
    'MAT': { nombre: 'Matemáticas',      clave: 'MAT', actividades: ['M1', 'M2'] },
    'TEC': { nombre: 'Tecnología',       clave: 'TEC', actividades: ['T1', 'T2'] },
    'ING': { nombre: 'Inglés',           clave: 'ING', actividades: ['I1'] }
};

const PROFESORES_POR_MATERIA = 10;

// '3º ESO A' -> '3º_ESO_A' (así se guardan las clases en Firebase)
function claseKey(clase) { return clase.replace(/\s/g, '_'); }
function grupoKey(n) { return 'Grupo_' + n; }

function iniciarFirebase(conAuth) {
    firebase.initializeApp(firebaseConfig);
    const db = firebase.database();
    // Solo para pruebas en el ordenador (emulador de Firebase)
    if (location.hostname === 'localhost' || location.hostname === '127.0.0.1') {
        db.useEmulator('127.0.0.1', 9000);
        if (conAuth) firebase.auth().useEmulator('http://127.0.0.1:9099');
    }
    return db;
}

// Escapa texto antes de meterlo en el HTML
function esc(t) {
    return String(t == null ? '' : t).replace(/[&<>"']/g, c =>
        ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
}

// Equipos de una "clase" del profesor: { '3º_ESO_A': [1,2,3], '3º_ESO_B': [4] }
// -> [{ clase: '3º ESO A', n: 1 }, ...] en orden de grupo y equipo
function equiposDeClase(equipos) {
    const lista = [];
    Object.keys(CLASES).forEach(c => {
        const nums = (equipos || {})[claseKey(c)];
        if (!nums) return;
        Object.values(nums).map(Number).sort((a, b) => a - b).forEach(n => {
            if (n >= 1 && n <= CLASES[c]) lista.push({ clase: c, n });
        });
    });
    return lista;
}

// Resumen legible: "3º A (todo) · 3º B (1, 2, 3)"
function resumenEquipos(equipos) {
    return Object.keys(CLASES).filter(c => (equipos || {})[claseKey(c)]).map(c => {
        const nums = Object.values(equipos[claseKey(c)]).map(Number).sort((a, b) => a - b);
        const corto = c.replace(' ESO', '');
        return nums.length === CLASES[c] ? `${corto} (todo)` : `${corto} (${nums.join(', ')})`;
    }).join(' · ');
}

// Un profesor puede entrar si tiene nombre y al menos una clase con materia y equipos
function profesorActivo(p) {
    return !!(p && p.nombre && Object.values(p.clases || {}).some(cl =>
        (cl.materias || []).length && equiposDeClase(cl.equipos).length));
}
