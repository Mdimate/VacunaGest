
-- ==========================================
-- VACUNAGEST
-- ESTRUCTURA INICIAL DE BASE DE DATOS
-- ==========================================

-- TABLA 1: PACIENTES

CREATE TABLE IF NOT EXISTS pacientes (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    tipo_documento VARCHAR(100) NOT NULL,
    numero_documento VARCHAR(40) NOT NULL,
    nombre_completo VARCHAR(150) NOT NULL,
    fecha_nacimiento DATE NOT NULL,
    sexo VARCHAR(30) NOT NULL,
    genero VARCHAR(50) NOT NULL,
    nacionalidad VARCHAR(150) NOT NULL,
    regimen VARCHAR(200) NOT NULL,
    eapb VARCHAR(500) NOT NULL,
    tipo_prioridad VARCHAR(1000) NOT NULL,
    telefono_1 VARCHAR(15) NOT NULL,
    telefono_2 VARCHAR(15),
    direccion VARCHAR(200) NOT NULL,
    barrio VARCHAR(200) NOT NULL,
    localidad VARCHAR(100) NOT NULL,
    fecha_registro TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT uq_paciente_documento
        UNIQUE (tipo_documento, numero_documento)
);

-- TABLA 2: VACUNADORES

CREATE TABLE IF NOT EXISTS vacunadores (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    nombre_completo VARCHAR(150) NOT NULL,
    correo VARCHAR(150) UNIQUE NOT NULL,
    activo BOOLEAN DEFAULT TRUE,
    fecha_registro TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP,
    numero_documento VARCHAR(40)
);

-- TABLA 3: JORNADAS

CREATE TABLE IF NOT EXISTS jornadas (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    nombre_jornada VARCHAR(150) NOT NULL,
    localidad_jornada VARCHAR(100) NOT NULL,
    fecha_jornada DATE NOT NULL,
    codigo_predio VARCHAR(50),
    fecha_registro TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP
);
