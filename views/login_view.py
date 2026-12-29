
import streamlit as st
from database.usuarios import iniciar_sesion, cambiar_clave


def mostrar_login():

    izquierda, centro, derecha = st.columns([1, 2, 1])

    with centro:

        st.markdown("""
            <h1 style="text-align: center; color: #087F8C;">
                💉 VacunaGest
            </h1>
            <p style="text-align: center;">
                Sistema de gestión de jornadas de vacunación
            </p>
        """, unsafe_allow_html=True)

        st.divider()

        st.subheader("Bienvenido a VacunaGest")

        st.caption("Ingresa tus credenciales para continuar.")

        with st.form("form_login", clear_on_submit=True):

            documento = st.text_input(
                "Número de documento",
                placeholder="Ingresa tu número de documento",
                max_chars=40
            )

            clave = st.text_input(
                "Contraseña",
                type="password"
            )

            ingresar = st.form_submit_button(
                "Iniciar sesión",
                type="primary",
                use_container_width=True
            )

        if ingresar:

            if not documento.strip() or not clave:
                st.warning("Completa todos los campos.")

            else:

                resultado = iniciar_sesion(documento, clave)

                if resultado["exito"]:

                    st.session_state["usuario"] = resultado["usuario"]

                    st.rerun()

                else:
                    st.error(resultado["mensaje"])

        st.caption(
            "¿Problemas de acceso? Contacta al administrador."
        )

        st.divider()

        st.markdown("""
            <p style="text-align: center; color: gray;">
                🔒 Acceso exclusivo para personal autorizado
                <br>
                VacunaGest © 2026
            </p>
        """, unsafe_allow_html=True)


def mostrar_cambio_clave():

    izquierda, centro, derecha = st.columns([1, 2, 1])

    with centro:

        st.title("🔐 Cambiar contraseña")

        st.info(
            "Por seguridad, debes cambiar tu contraseña inicial "
            "antes de ingresar a VacunaGest."
        )

        with st.form("form_cambio_clave", clear_on_submit=True):

            clave_actual = st.text_input(
                "Contraseña actual",
                type="password"
            )

            nueva_clave = st.text_input(
                "Nueva contraseña",
                type="password"
            )

            confirmar_clave = st.text_input(
                "Confirmar nueva contraseña",
                type="password"
            )

            cambiar = st.form_submit_button(
                "Actualizar contraseña",
                type="primary",
                use_container_width=True
            )

        if cambiar:

            if not clave_actual or not nueva_clave or not confirmar_clave:
                st.warning("Completa todos los campos.")

            elif nueva_clave != confirmar_clave:
                st.error("Las contraseñas no coinciden.")

            else:

                resultado = cambiar_clave(
                    st.session_state["usuario"]["id"],
                    clave_actual,
                    nueva_clave
                )

                if resultado["exito"]:

                    st.session_state.clear()
                    st.session_state["mensaje_login"] = (
                        "Contraseña actualizada. Inicia sesión nuevamente."
                    )

                    st.rerun()

                else:
                    st.error(resultado["mensaje"])

        if st.button("Cerrar sesión"):
            cerrar_sesion()


def cerrar_sesion():

    st.session_state.clear()
    st.rerun()
