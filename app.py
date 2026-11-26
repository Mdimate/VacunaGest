from database.pacientes import registrar_paciente
from interfaces.login import (
    mostrar_login,
    mostrar_cambio_clave,
    cerrar_sesion
)
from datetime import date
import streamlit as st
from interfaces.gestion_usuarios import mostrar_gestion_usuarios


st.set_page_config(
    page_title="VacunaGest | Prototipo",
    page_icon="💉",
    layout="wide"
)

# ==========================================
# CONTROL DE AUTENTICACIÓN
# ==========================================

if "usuario" not in st.session_state:
    st.session_state["usuario"] = None

if st.session_state["usuario"] is None:

    if "mensaje_login" in st.session_state:
        st.success(st.session_state.pop("mensaje_login"))

    mostrar_login()
    st.stop()

usuario = st.session_state["usuario"]

if usuario["cambio_clave"]:
    mostrar_cambio_clave()
    st.stop()

rol = usuario["rol"].strip().upper()

if rol not in ("ADMINISTRADOR", "SUPERVISOR", "VACUNADOR"):
    st.error("No tienes permisos para acceder al sistema.")

    if st.button("Cerrar sesión"):
        cerrar_sesion()

    st.stop()


# ==========================================
# CATÁLOGOS
# ==========================================

BIOLOGICOS = [
    "BCG", "Hepatitis B", "Pentavalente", "Polio",
    "Rotavirus", "Varicela", "Triple viral", "DPT",
    "VPH", "TDPa (gestantes)",
    "Influenza (gestantes)", "VSR (gestantes)",
    "Neumococo 23", "Neumococo 13",
    "Sarampión-Rubéola", "Fiebre amarilla",
    "Hepatitis A", "Influenza", "TD", "DPTa"
]

TIPOS_DE_DOCUMENTO = [
    "ADULTO SIN IDENTIFICACION",
    "CEDULA DE CIUDADANIA",
    "CARNET DIPLOMATICO",
    "CEDULA EXTRANJERIA",
    "DOCUMENTO NACIONAL DE IDENTIDAD (DEL PAIS DE ORIGEN)",
    "MENOR SIN IDENTIFICACION",
    "NACIDO VIVO",
    "PASAPORTE",
    "PERMISO ESPECIAL",
    "PERMISO POR PROTECCION TEMPORAL",
    "REGISTRO CIVIL",
    "SALVO CONDUCTO",
    "TARJETA DE EXTRANJERIA",
    "TARJETA DE IDENTIDAD"
]

SEXO = ["HOMBRE", "INTERSEXUAL", "MUJER"]

GENERO = [
    "FEMENINO", "MASCULINO", "NO BINARIO",
    "MUJER TRANSGENERO", "HOMBRE TRANSGENERO"
]

NACIONALIDAD = ["COLOMBIANA", "VENEZOLANA", "OTRA"]

REGIMEN = [
    "SUBSIDIADO",
    "CONTRIBUTIVO",
    "REGIMEN DE EXCEPCION / ESPECIAL",
    "VINCULADO",
    "NO ASEGURADO"
]

EAPB = [
    "CAPITAL SALUD EPSS",
    "ALIANSALUD EPS S.A",
    "COMPENSAR E.P.S",
    "COOMEVA E.P.S. S.A",
    "COOSALUD",
    "ECOPETROL (COORDINACIÓN DE SALUD BOGOTÁ)",
    "FAMISANAR EPS LTDA",
    "CAFAM - COLSUBSIDIO",
    "FOMAG (FONDO NACIONAL DE PRESTACIONES SOCIALES DEL MAGISTERIO)",
    "FPS FERROCARRILES NACIONALES",
    "MALLAMAS EPS-(INDIGENA)",
    "MEDIMAS EPS",
    "NUEVA EMPRESA PROMOTORA DE SALUD S.A.",
    "SALUD TOTAL S.A. ENTIDAD PROMOTORA DE SALUD",
    "SANIDAD MILITAR",
    "SANIDAD SECCIONAL BOGOTA-CUNDINAMARCA POLICIA NACIONAL",
    "SANITAS S.A. E.P.S.",
    "SERVICIO OCCIDENTAL DE SALUD S.A. - S.O.S. EPS",
    "SURA EPS",
    "UNICAJAS EPS",
    "UNISALUD",
    "COMFACUNDI",
    "CRUZ BLANCA",
    "MAGISTERIO-FIDUPREVISORA",
    "SALUD VIDA",
    "SOS",
    "OTRO"
]

TIPO_PRIORIDAD = [
    "MENORES DE 5 AÑOS CON ESQUEMA DE VACUNACION INCOMPLETO SUSC",
    "NIÑOS Y NIÑAS SUSCEPTIBLES CAPITAL SALUD PARA VACUNACIÓN VPH",
    "MENORES DE 5 AÑOS CON ESQUEMA DE VACUNACION INCOMPLETO COH",
    "DERIVACION ALERTAS - VACUNACION",
    "POBLACION GENERAL - VACUNACION"
]

LOCALIDAD = [
    "USAQUÉN", "CHAPINERO", "SANTA FE",
    "SAN CRISTÓBAL", "USME", "TUNJUELITO",
    "BOSA", "KENNEDY", "FONTIBÓN",
    "ENGATIVÁ", "SUBA", "BARRIOS UNIDOS",
    "TEUSAQUILLO", "LOS MÁRTIRES",
    "ANTONIO NARIÑO", "PUENTE ARANDA",
    "LA CANDELARIA", "RAFAEL URIBE URIBE",
    "CIUDAD BOLÍVAR", "SUMAPAZ"
]

JORNADA = LOCALIDAD + [
    "URI USAQUEN",
    "URI SUBA",
    "URI ENGATIVA",
    "URI BARRIOS UNIDOS",
    "URI TEUSAQUILLO",
    "CC TIERRA DEL SOL",
    "CIAI G1",
    "FUMDIR G10",
    "FUMDIR G7",
    "FUMDIR G12",
    "CASA SANTAMARIA",
    "BOSQUE POPULAR",
    "UT SERSOCIAL",
    "CIAI GRUPO 3",
    "Kids First Foundation",
    "CAMINO",
    "UPI FLORIDA",
    "COLEGIO"
]

TIPOS_DOSIS = [
    "DOSIS ÚNICA",
    "PRIMERA DOSIS",
    "SEGUNDA DOSIS",
    "TERCERA DOSIS",
    "REFUERZO",
    "OTRA"
]

# ==========================================
# FUNCIONES
# ==========================================

def calcular_edad(nacimiento: date, referencia: date) -> int:
    return referencia.year - nacimiento.year - (
        (referencia.month, referencia.day)
        < (nacimiento.month, nacimiento.day)
    )


def validar_telefono(telefono):
    return (
        telefono.isascii()
        and telefono.isdigit()
        and 7 <= len(telefono) <= 10
    )


def validar_documento(documento):
    # Permite números y letras para documentos extranjeros.
    return (
        3 <= len(documento) <= 40
        and documento.isascii()
        and documento.isalnum()
    )



# ==========================================
# MENÚ PRINCIPAL
# ==========================================

st.title("💉 VacunaGest")

st.caption(
    "Sistema de gestión de jornadas de vacunación | "
    "Entorno de pruebas - Solo datos ficticios"
)

with st.sidebar:

    st.title("💉 VacunaGest")

    st.divider()

    st.markdown("### Bienvenido(a)")

    st.write(usuario["nombre_completo"])

    st.caption(f"Rol: {rol}")

    st.divider()

    if rol == "ADMINISTRADOR":
        opciones = [
            "Inicio",
            "Registrar atención",
            "Gestión de usuarios",
            "Reportes"
        ]

    elif rol == "SUPERVISOR":
        opciones = [
            "Inicio",
            "Reportes"
        ]

    elif rol == "VACUNADOR":
        opciones = [
            "Inicio",
            "Registrar atención"
        ]

    pagina = st.radio(
        "Navegación",
        opciones,
        key="menu_principal"
    )

    st.divider()

    if st.button(
        "Cerrar sesión",
        use_container_width=True
    ):
        cerrar_sesion()

# ==========================================
# INICIO
# ==========================================

if pagina == "Inicio":

    st.subheader("Panel principal")

    a, b, c = st.columns(3)

    a.metric("Usuarios vacunados", "0")
    b.metric("Dosis aplicadas", "0")
    c.metric("Jornadas", "0")

    st.info(
        "Los indicadores estarán disponibles "
        "cuando conectemos PostgreSQL."
    )

# ==========================================
# REGISTRAR ATENCIÓN
# ==========================================

elif pagina == "Registrar atención":

    st.subheader("Registro de atención")

    with st.form("registro"):

        # ----------------------------------
        # IDENTIFICACIÓN
        # ----------------------------------

        st.markdown("### 1. Datos de identificación")

        col1, col2 = st.columns(2)

        with col1:
            tipo_documento = st.selectbox(
                "Tipo de documento",
                ["SELECCIONE"] + TIPOS_DE_DOCUMENTO
            )

            documento = st.text_input(
                "Número de documento"
            )

            nombre = st.text_input(
                "Nombre completo"
            )

            nacimiento = st.date_input(
                "Fecha de nacimiento",
                value=date(2000, 1, 1),
                min_value=date(1900, 1, 1),
                max_value=date.today()
            )

            sexo = st.selectbox(
                "Sexo",
                ["SELECCIONE"] + SEXO
            )

        with col2:
            genero = st.selectbox(
                "Género",
                ["SELECCIONE"] + GENERO
            )

            nacionalidad = st.selectbox(
                "Nacionalidad",
                ["SELECCIONE"] + NACIONALIDAD
            )

            regimen = st.selectbox(
                "Régimen",
                ["SELECCIONE"] + REGIMEN
            )

            eapb = st.selectbox(
                "EAPB",
                ["SELECCIONE"] + EAPB
            )

            tipo_prioridad = st.selectbox(
                "Tipo de prioridad",
                ["SELECCIONE"] + TIPO_PRIORIDAD
            )

        # ----------------------------------
        # CONTACTO Y RESIDENCIA
        # ----------------------------------

        st.markdown("### 2. Contacto y residencia")

        col3, col4 = st.columns(2)

        with col3:
            telefono_1 = st.text_input(
                "Teléfono 1"
            )

            direccion = st.text_input(
                "Dirección de residencia"
            )

            localidad_residencia = st.selectbox(
                "Localidad de residencia",
                ["SELECCIONE"] + LOCALIDAD
            )

        with col4:
            telefono_2 = st.text_input(
                "Teléfono 2 (opcional)"
            )

            barrio = st.text_input(
                "Barrio de residencia"
            )

        # ----------------------------------
        # JORNADA
        # ----------------------------------

        st.markdown("### 3. Información de la jornada")

        col5, col6 = st.columns(2)

        with col5:
            fecha_atencion = st.date_input(
                "Fecha de atención",
                value=date.today(),
                max_value=date.today()
            )

            localidad_jornada = st.selectbox(
                "Localidad de la jornada",
                ["SELECCIONE"] + LOCALIDAD
            )

            codigo_predio = st.text_input(
                "Código de predio"
            )

        with col6:
            nombre_jornada = st.selectbox(
                "Jornada",
                ["SELECCIONE"] + JORNADA
            )

            nombre_vacunador = st.text_input(
                "Nombre del vacunador"
            )

        # ----------------------------------
        # VACUNACIÓN
        # ----------------------------------

        st.markdown("### 4. Registro de vacunación")

        biologicos = st.multiselect(
            "Biológicos aplicados",
            BIOLOGICOS
        )

        tipos_dosis = {}

        if biologicos:
            st.markdown("#### Tipo de dosis por biológico")

            for biologico in biologicos:
                tipos_dosis[biologico] = st.selectbox(
                    f"Tipo de dosis - {biologico}",
                    ["SELECCIONE"] + TIPOS_DOSIS,
                    key=f"dosis_{biologico}"
                )

        observaciones = st.text_area(
            "Observaciones (solo datos ficticios)"
        )

        enviar = st.form_submit_button(
            "Validar registro",
            type="primary"
        )

    # ======================================
    # VALIDACIONES
    # ======================================

    if enviar:

        campos_obligatorios = [
            documento.strip(),
            nombre.strip(),
            telefono_1.strip(),
            direccion.strip(),
            barrio.strip(),
            nombre_vacunador.strip(),
            codigo_predio.strip()
        ]

        selecciones_obligatorias = [
            tipo_documento,
            sexo,
            genero,
            nacionalidad,
            regimen,
            eapb,
            tipo_prioridad,
            localidad_residencia,
            localidad_jornada,
            nombre_jornada
        ]

        if not all(campos_obligatorios):
            st.error(
                "Debes completar todos los campos obligatorios."
            )

        elif "SELECCIONE" in selecciones_obligatorias:
            st.error(
                "Debes completar todos los campos de selección."
            )

        elif not validar_documento(documento.strip()):
            st.error(
                "El documento debe tener entre 3 y 40 "
                "caracteres alfanuméricos, sin espacios."
            )

        elif (
            not nombre.replace(" ", "").isalpha()
            or len(nombre.strip()) < 3
        ):
            st.error(
                "El nombre debe contener letras y espacios "
                "y tener mínimo 3 caracteres."
            )

        elif not validar_telefono(telefono_1.strip()):
            st.error(
                "El teléfono 1 debe tener entre 7 y 10 dígitos."
            )

        elif telefono_2.strip() and not validar_telefono(
            telefono_2.strip()
        ):
            st.error(
                "El teléfono 2 debe tener entre 7 y 10 dígitos."
            )

        elif nacimiento > fecha_atencion:
            st.error(
                "La fecha de nacimiento no puede ser "
                "posterior a la fecha de atención."
            )

        elif not biologicos:
            st.error(
                "Debes seleccionar al menos un biológico."
            )

        elif any(
            dosis == "SELECCIONE"
            for dosis in tipos_dosis.values()
        ):
            st.error(
                "Debes seleccionar el tipo de dosis "
                "para cada biológico."
            )

        
        else:
            edad = calcular_edad(
                nacimiento,
                fecha_atencion
            )

            datos_paciente = {
                "tipo_documento": tipo_documento,
                "numero_documento": documento.strip(),
                "nombre_completo": nombre.strip(),
                "fecha_nacimiento": nacimiento,
                "sexo": sexo,
                "genero": genero,
                "nacionalidad": nacionalidad,
                "regimen": regimen,
                "eapb": eapb,
                "tipo_prioridad": tipo_prioridad,
                "telefono_1": telefono_1.strip(),
                "telefono_2": telefono_2.strip() or None,
                "direccion": direccion.strip(),
                "barrio": barrio.strip(),
                "localidad": localidad_residencia
            }

            resultado = registrar_paciente(datos_paciente)

            if resultado["exito"]:

                st.success(
                    "¡Paciente guardado correctamente "
                    "en PostgreSQL!"
                )

                st.markdown("### Resumen de la atención")

                st.write("**Paciente:**", nombre)
                st.write("**Documento:**", documento)
                st.write("**Edad:**", f"{edad} años")

                st.write(
                    "**Localidad de residencia:**",
                    localidad_residencia
                )

                st.write(
                    "**Localidad de la jornada:**",
                    localidad_jornada
                )

                st.write("**Jornada:**", nombre_jornada)
                st.write("**Vacunador:**", nombre_vacunador)
                st.write("**Fecha:**", fecha_atencion)

                st.markdown("#### Dosis seleccionadas")

                for biologico, dosis in tipos_dosis.items():
                    st.write(f"💉 {biologico}: {dosis}")

                st.info(
                    "El paciente fue guardado en PostgreSQL. "
                    "La jornada y las aplicaciones de vacunas "
                    "todavía no se han almacenado."
                )

            else:
                st.error(resultado["mensaje"])

            st.success(
                "¡Registro validado correctamente!"
            )

            st.markdown("### Resumen de la atención")

            st.write("**Paciente:**", nombre)
            st.write("**Documento:**", documento)
            st.write("**Edad:**", f"{edad} años")
            st.write(
                "**Localidad de residencia:**",
                localidad_residencia
            )
            st.write(
                "**Localidad de la jornada:**",
                localidad_jornada
            )
            st.write("**Jornada:**", nombre_jornada)
            st.write("**Vacunador:**", nombre_vacunador)
            st.write("**Fecha:**", fecha_atencion)

            st.markdown("#### Dosis registradas")

            for biologico, dosis in tipos_dosis.items():
                st.write(f"💉 {biologico}: {dosis}")

            st.info(
                "Simulación completada. "
                "Los datos todavía no se guardan."
            )

# ==========================================
# REPORTES
# ==========================================

elif pagina == "Reportes":

    st.subheader("Reportes")

    st.info(
        "Próximamente: consolidados por jornada, "
        "localidad, EAPB, vacunador y biológico."
    )

# ==========================================
# GESTIÓN DE USUARIOS
# ==========================================

elif pagina == "Gestión de usuarios":

    mostrar_gestion_usuarios()