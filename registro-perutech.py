import streamlit as st
import pandas as pd
import json
import os

# --- VARIABLES GLOBALES ---
ARCHIVO_DATOS = "personas.json"
usuario_admin = "admin"
contrasena_admin = "123456PT*"

# --- FUNCIONES DE PERSISTENCIA ---
def cargar_datos():
    if os.path.exists(ARCHIVO_DATOS):
        try:
            with open(ARCHIVO_DATOS, "r", encoding="utf-8") as f:
                return json.load(f)
        except json.JSONDecodeError:
            return []
    return []

def guardar_datos(personas):
    with open(ARCHIVO_DATOS, "w", encoding="utf-8") as f:
        json.dump(personas, f, indent=4, ensure_ascii=False)

# --- FUNCIONES CRUD ---
def registrar_persona(nombre, dni, residencia, celular):
    personas = cargar_datos()
    for p in personas:
        if p["DNI"] == dni:
            st.error("❌ El DNI ingresado ya existe.")
            return
    persona = {
        "Nombres y Apellidos": nombre,
        "DNI": dni,
        "Residencia": residencia,
        "Celular": celular
    }
    personas.append(persona)
    guardar_datos(personas)
    st.success("✅ Registro agregado correctamente.")

def actualizar_persona(index, nombre, dni, residencia, celular):
    personas = cargar_datos()
    if 0 <= index < len(personas):
        personas[index] = {
            "Nombres y Apellidos": nombre,
            "DNI": dni,
            "Residencia": residencia,
            "Celular": celular
        }
        guardar_datos(personas)
        st.success("✅ Registro actualizado correctamente.")

def eliminar_persona(index):
    personas = cargar_datos()
    if 0 <= index < len(personas):
        personas.pop(index)
        guardar_datos(personas)
        st.success("🗑️ Registro eliminado correctamente.")

def exportar_excel():
    personas = cargar_datos()
    if not personas:
        st.warning("⚠️ No hay datos para exportar.")
        return
    df = pd.DataFrame(personas)
    df.to_excel("personas.xlsx", index=False)
    st.download_button("⬇️ Descargar Excel", data=open("personas.xlsx", "rb").read(), file_name="personas.xlsx")
    guardar_datos([])  # Limpia los datos
    st.info("Datos exportados y limpiados correctamente.")

# --- INTERFAZ PRINCIPAL ---
def pagina_participante():
    st.header("🧾 Registro de Participantes - PERUTECH FEST")

    with st.form("registro_participante"):
        nombre = st.text_input("Nombres y Apellidos").upper()
        dni = st.text_input("Número de DNI").upper()
        residencia = st.text_input("Lugar de Residencia").upper()
        celular = st.text_input("Número de Celular").upper()
        registrar = st.form_submit_button("Registrar")

        if registrar:
            if nombre and dni and residencia and celular:
                registrar_persona(nombre, dni, residencia, celular)
            else:
                st.warning("Por favor, complete todos los campos.")

def pagina_admin():
    st.header("👨‍💻 Panel de Administración - PERUTECH FEST")
    personas = cargar_datos()

    st.subheader("Registrar o Actualizar Datos")
    with st.form("form_admin"):
        nombre = st.text_input("Nombres y Apellidos").upper()
        dni = st.text_input("Número de DNI").upper()
        residencia = st.text_input("Lugar de Residencia").upper()
        celular = st.text_input("Número de Celular").upper()
        registrar = st.form_submit_button("Registrar")
        if registrar:
            if nombre and dni and residencia and celular:
                registrar_persona(nombre, dni, residencia, celular)
            else:
                st.warning("Complete todos los campos.")

    st.divider()
    st.subheader("🔍 Buscar por DNI")
    dni_buscar = st.text_input("Ingrese DNI para buscar").upper()
    if st.button("Buscar"):
        filtradas = [p for p in personas if p["DNI"] == dni_buscar]
        if filtradas:
            st.success(f"Se encontró {len(filtradas)} registro(s).")
            st.dataframe(filtradas)
        else:
            st.warning("No se encontró ningún registro.")

    st.divider()
    st.subheader("📋 Tabla de Registros")
    if personas:
        df = pd.DataFrame(personas)
        st.dataframe(df, use_container_width=True)
    else:
        st.info("Sin registros cargados.")

    st.divider()
    st.subheader("📤 Exportar Datos")
    exportar_excel()

def login_admin():
    st.title("🔐 Acceso de Administrador")
    user = st.text_input("Usuario")
    password = st.text_input("Contraseña", type="password")

    if st.button("Iniciar Sesión"):
        if user == usuario_admin and password == contrasena_admin:
            st.session_state["admin_autenticado"] = True
            st.success("✅ Acceso concedido.")
            st.rerun()
        else:
            st.error("❌ Usuario o contraseña incorrectos.")

# --- MENÚ PRINCIPAL ---
def main():
    st.set_page_config(page_title="Sistema de Registro - PERUTECH FEST", layout="wide")

    st.sidebar.image("logo.jpg", use_container_width=True)
    opcion = st.sidebar.radio("Menú principal", ["Inicio", "Participante", "Administrador"])

    if opcion == "Inicio":
        st.title("🎉 Bienvenido a PERUTECH FEST")
        st.markdown("""
        **Ahorra y gana con PERUTECH ASESORES TECNOLÓGICOS**  
        Usa este sistema para registrar a los participantes del evento o acceder al panel de administración.
        """)
    elif opcion == "Participante":
        pagina_participante()
    elif opcion == "Administrador":
        if st.session_state.get("admin_autenticado"):
            pagina_admin()
        else:
            login_admin()

if __name__ == "__main__":
    main()