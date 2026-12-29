
import streamlit as st

from database.vacunadores import crear_vacunador


def mostrar_registro_vacunadores():

    usuario = st.session_state.get("usuario")

    # Validar permisos de acceso

    if (
        not usuario
        or usuario["rol"] != "ADMINISTRADOR"
        or usuario["cambio_clave"]
    ):
        st.error("No tiene permisos para acceder a esta sección.")
        return

    st.subheader("Registrar nuevo vacunador")

    st.caption(
        "Complete la información del profesional "
        "para crear su perfil y cuenta de acceso."
    )

    # Mostrar confirmación después del registro

    mensaje = st.session_state.pop(
        "mensaje_registro_vacunador", None
    )

    if mensaje:
        st.success(mensaje)

    # Formulario de registro

    with st.form("form_registro_vacunador"):

        st.markdown("#### Información del profesional")

        nombre = st.text_input(
            "Nombre completo *",
            max_chars=150
        )

        col1, col2 = st.columns(2)

        with col1:
            documento = st.text_input(
                "Número de documento *",
                max_chars=40
            )

        with col2:
            correo = st.text_input(
                "Correo electrónico *",
                max_chars=150
            )

        st.divider()

        st.markdown("#### Credenciales de acceso")

        col3, col4 = st.columns(2)

        with col3:
            clave = st.text_input(
                "Contraseña temporal *",
                type="password",
                help="Debe contener mínimo 12 caracteres."
            )

        with col4:
            confirmar_clave = st.text_input(
                "Confirmar contraseña *",
                type="password"
            )

        st.info(
            "El usuario tendrá el rol VACUNADOR y deberá "
            "cambiar su contraseña en el primer inicio de sesión."
        )

        enviado = st.form_submit_button(
            "Registrar vacunador",
            type="primary",
            use_container_width=True
        )

    if enviado:

        # Validar campos obligatorios

        if not all([
            nombre.strip(),
            documento.strip(),
            correo.strip(),
            clave,
            confirmar_clave
        ]):
            st.warning("Complete todos los campos obligatorios.")
            return

        if len(clave) < 12:
            st.warning(
                "La contraseña debe tener mínimo 12 caracteres."
            )
            return

        if clave != confirmar_clave:
            st.warning("Las contraseñas no coinciden.")
            return

        datos = {
            "nombre_completo": nombre,
            "numero_documento": documento,
            "correo": correo,
            "clave": clave
        }

        with st.spinner("Registrando vacunador..."):

            resultado = crear_vacunador(
                usuario["id"],
                datos
            )

        if resultado["exito"]:

            st.session_state["mensaje_registro_vacunador"] = (
                resultado["mensaje"]
            )

            st.rerun()

        else:
            st.error(resultado["mensaje"])
