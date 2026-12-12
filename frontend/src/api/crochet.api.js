import axios from "axios";

function obtenerCookie(nombre) {
  const valor = `; ${document.cookie}`;
  const partes = valor.split(`; ${nombre}=`);
  if (partes.length === 2) return partes.pop().split(";").shift();
  return null;
}

const crochetApi = axios.create({
  baseURL: "http://127.0.0.1:8000/api/",
  withCredentials: true,
});

crochetApi.interceptors.request.use((config) => {
  const metodo = (config.method || "").toUpperCase();
  if (["POST", "PUT", "PATCH", "DELETE"].includes(metodo)) {
    const csrfToken = obtenerCookie("csrftoken");
    if (csrfToken) {
      config.headers["X-CSRFToken"] = csrfToken;
    }
  }
  return config;
});

export const loginUsuario = (credenciales) =>
  crochetApi.post("accounts/login/", credenciales);

export const obtenerPerfil = () => crochetApi.get("accounts/perfil/");

export const obtenerPiezas = () => crochetApi.get("productos/piezas/");

export const obtenerMateriales = () => crochetApi.get("productos/materiales/");

export const crearMaterial = (datos) =>
  crochetApi.post("productos/materiales/", datos);