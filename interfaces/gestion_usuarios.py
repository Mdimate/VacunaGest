
import streamlit as st
import pandas as pd

from database.usuarios import listar_usuarios
from interfaces.registro_vacunadores import mostrar_registro_vacunadores


def mostrar_consulta_usuarios():

    # Verificar sesión y permisos
    usuario = st.session_state.get("usuario")

    if (
        not usuario
        or usuario["rol"].strip().upper() != "ADMINISTRADOR"
        or usuario["cambio_clave"]
    ):
        st.error("No tienes permisos para acceder a este módulo.")
        return

    st.subheader("👥 Gestión de usuarios")

    st.caption(
        "Administra las cuentas de acceso a VacunaGest."
    )

    # Consultar usuarios
    resultado = listar_usuarios(usuario["id"])

    if not resultado["exito"]:
        st.error(resultado["mensaje"])
        return

    usuarios = resultado["usuarios"]

    if not usuarios:
        st.info("No hay usuarios registrados.")
        return

    df = pd.DataFrame(usuarios)

    # ==========================================
    # INDICADORES
    # ==========================================

    total = len(df)
    activos = int(df["activo"].sum())
    inactivos = total - activos
    vacunadores = int((df["rol"] == "VACUNADOR").sum())

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total usuarios", total)
    col2.metric("Usuarios activos", activos)
    col3.metric("Usuarios inactivos", inactivos)
    col4.metric("Vacunadores", vacunadores)

    st.divider()

    # ==========================================
    # FILTROS
    # ==========================================

    st.markdown("### Usuarios registrados")

    col1, col2, col3 = st.columns([2, 1, 1])

    with col1:

        buscar = st.text_input(
            "Buscar usuario",
            placeholder="Nombre o número de documento"
        )

    with col2:

        filtro_rol = st.selectbox(
            "Rol",
            [
                "TODOS",
                "ADMINISTRADOR",
                "SUPERVISOR",
                "VACUNADOR"
            ]
        )

    with col3:

        filtro_estado = st.selectbox(
            "Estado",
            ["TODOS", "ACTIVO", "INACTIVO"]
        )

    df_filtrado = df.copy()

    if buscar.strip():

        texto = buscar.strip()

        df_filtrado = df_filtrado[
            df_filtrado["nombre_completo"].str.contains(
                texto,
                case=False,
                regex=False,
                na=False
            )
            |
            df_filtrado["numero_documento"].astype(str).str.contains(
                texto,
                regex=False,
                na=False
            )
        ]

    if filtro_rol != "TODOS":

        df_filtrado = df_filtrado[
            df_filtrado["rol"] == filtro_rol
        ]

    if filtro_estado != "TODOS":

        estado = filtro_estado == "ACTIVO"

        df_filtrado = df_filtrado[
            df_filtrado["activo"] == estado
        ]

    # ==========================================
    # TABLA DE USUARIOS
    # ==========================================

    df_filtrado = df_filtrado.copy()

    df_filtrado["activo"] = df_filtrado["activo"].map(
        {True: "ACTIVO", False: "INACTIVO"}
    )

    df_filtrado["cambio_clave"] = df_filtrado["cambio_clave"].map(
        {True: "PENDIENTE", False: "COMPLETADO"}
    )

    tabla = df_filtrado[[
        "numero_documento",
        "nombre_completo",
        "correo",
        "rol",
        "activo",
        "cambio_clave",
        "fecha_registro",
        "ultimo_acceso"
    ]].rename(columns={
        "numero_documento": "Documento",
        "nombre_completo": "Nombre completo",
        "correo": "Correo electrónico",
        "rol": "Rol",
        "activo": "Estado",
        "cambio_clave": "Cambio de contraseña",
        "fecha_registro": "Fecha de registro",
        "ultimo_acceso": "Último acceso"
    })

    st.dataframe(
        tabla,
        use_container_width=True,
        hide_index=True
    )

    st.caption(
        f"Mostrando {len(tabla)} de {total} usuarios."
    )


def mostrar_gestion_usuarios():

    usuario = st.session_state.get("usuario")

    if (
        not usuario
        or usuario["rol"] != "ADMINISTRADOR"
        or usuario["cambio_clave"]
    ):
        st.error("No tiene permisos para acceder a esta sección.")
        return

    tab1, tab2 = st.tabs([
        "Consultar usuarios",
        "Registrar vacunador"
    ])

    with tab1:
        mostrar_consulta_usuarios()

    with tab2:
        mostrar_registro_vacunadores()


        