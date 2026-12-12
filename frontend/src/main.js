import './style.css';
import {
  loginUsuario,
  obtenerPerfil,
  obtenerPiezas,
  obtenerMateriales,
  crearMaterial,
} from './api/crochet.api.js';

const app = document.querySelector('#app');

app.innerHTML = `
  <div class="contenedor">
    <header class="encabezado">
      <h1>Trazabilidad y Costeo de Crochet - Barinas</h1>
      <span class="badge">Django REST Framework + Vite.js + Autenticación</span>
    </header>

    <section class="tarjeta">
      <h2>Autenticación de Usuario</h2>
      <p id="estado-sesion" class="mensaje">Verificando sesión...</p>
      <form id="form-login" class="formulario">
        <input type="text" id="username" placeholder="Usuario" required />
        <input type="password" id="password" placeholder="Contraseña" required />
        <button type="submit">Iniciar Sesión</button>
      </form>
      <p id="mensaje-login" class="mensaje"></p>
    </section>

    <section class="tarjeta">
      <h2>Registrar Nuevo Material / Insumo</h2>
      <form id="form-material" class="formulario">
        <input type="text" id="nombre" placeholder="Nombre (ej. Algodón)" required />
        <input type="text" id="costo_unidad" placeholder="Costo (ej. 0.90)" required />
        <input type="text" id="unidad_medida" placeholder="Unidad (ej. 10 gramos)" required />
        <button type="submit">Guardar Material</button>
      </form>
      <p id="mensaje-form" class="mensaje"></p>
    </section>

    <div id="contenido" class="grid-listas">Cargando datos desde el backend...</div>
  </div>
`;

async function verificarSesion() {
  const estado = document.querySelector('#estado-sesion');
  try {
    const res = await obtenerPerfil();
    const usuario = res.data.username || res.data.email || 'Usuario autenticado';
    estado.textContent = `Sesión activa como: ${usuario}`;
    estado.style.color = '#4ade80';
  } catch {
    estado.textContent = 'Sin sesión activa (inicia sesión para crear o editar registros).';
    estado.style.color = '#facc15';
  }
}

async function cargarDatos() {
  const contenedor = document.querySelector('#contenido');
  try {
    const [resPiezas, resMateriales] = await Promise.all([
      obtenerPiezas(),
      obtenerMateriales(),
    ]);

    const piezasHTML = resPiezas.data
      .map(
        (p) => `
        <li>
          <strong>${p.nombre}</strong> — ${p.descripcion}
          <br /><small>Tejedor: ${p.tejedor_username}</small>
        </li>`
      )
      .join('');

    const materialesHTML = resMateriales.data
      .map(
        (m) => `
        <li>
          <strong>${m.nombre}</strong>: $${m.costo_unidad} <span>(${m.unidad_medida})</span>
        </li>`
      )
      .join('');

    contenedor.innerHTML = `
      <section class="tarjeta">
        <h2>Piezas de Crochet</h2>
        <ul class="lista">${piezasHTML || '<li>No hay piezas registradas.</li>'}</ul>
      </section>
      <section class="tarjeta">
        <h2>Materiales e Insumos</h2>
        <ul class="lista">${materialesHTML || '<li>No hay materiales registrados.</li>'}</ul>
      </section>
    `;
  } catch (error) {
    contenedor.innerHTML = `
      <p class="error">
        Error al conectar con la API de Django. Verifica que el servidor esté encendido en http://127.0.0.1:8000.
      </p>
    `;
    console.error(error);
  }
}

document.querySelector('#form-login').addEventListener('submit', async (e) => {
  e.preventDefault();
  const estado = document.querySelector('#estado-sesion');
  const credenciales = {
    username: document.querySelector('#username').value.trim(),
    password: document.querySelector('#password').value,
  };

  try {
    await loginUsuario(credenciales);
    e.target.reset();
    await verificarSesion();
  } catch (error) {
    estado.textContent = 'Credenciales inválidas o error al iniciar sesión.';
    estado.style.color = '#f87171';
    console.error(error);
  }
});

document.querySelector('#form-material').addEventListener('submit', async (e) => {
  e.preventDefault();
  const mensaje = document.querySelector('#mensaje-form');
  const costoLimpio = document
    .querySelector('#costo_unidad')
    .value.trim()
    .replace(',', '.');

  const nuevoMaterial = {
    nombre: document.querySelector('#nombre').value.trim(),
    costo_unidad: costoLimpio,
    unidad_medida: document.querySelector('#unidad_medida').value.trim(),
  };

  try {
    await crearMaterial(nuevoMaterial);
    mensaje.textContent = 'Material registrado correctamente en la base de datos.';
    mensaje.style.color = '#4ade80';
    e.target.reset();
    await cargarDatos();
  } catch (error) {
    const status = error.response?.status;
    if (status === 403) {
      mensaje.textContent = 'Acceso denegado (403): inicia sesión primero para guardar materiales.';
    } else {
      mensaje.textContent = 'Error al guardar el material. Revisa los datos ingresados.';
    }
    mensaje.style.color = '#f87171';
    console.error(error);
  }
});

verificarSesion();
cargarDatos();