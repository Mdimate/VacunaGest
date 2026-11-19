--
-- PostgreSQL database dump
--

\restrict hbOf4xpV811iKRIGoldL4oIZQ8SUOEGYA5M74qUkL8HkTtIJHoQNBFsrYf2pbO2

-- Dumped from database version 17.12
-- Dumped by pg_dump version 17.12

-- Started on 2026-11-19 12:24:52

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- TOC entry 234 (class 1259 OID 16546)
-- Name: actualizaciones_masivas; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.actualizaciones_masivas (
    id bigint NOT NULL,
    usuario_id bigint NOT NULL,
    nombre_archivo character varying(255),
    estado_destino character varying(330) NOT NULL,
    total_registros integer DEFAULT 0 NOT NULL,
    registros_actualizados integer DEFAULT 0 NOT NULL,
    registros_fallidos integer DEFAULT 0 NOT NULL,
    observaciones text,
    fecha_actualizacion timestamp with time zone DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT chk_cantidades_actualizacion CHECK (((total_registros >= 0) AND (registros_actualizados >= 0) AND (registros_fallidos >= 0) AND ((registros_actualizados + registros_fallidos) <= total_registros))),
    CONSTRAINT chk_estado_destino CHECK (((estado_destino)::text = ANY ((ARRAY['PENDIENTE'::character varying, 'CARGADO'::character varying, 'OBSERVADO'::character varying])::text[])))
);


ALTER TABLE public.actualizaciones_masivas OWNER TO postgres;

--
-- TOC entry 233 (class 1259 OID 16545)
-- Name: actualizaciones_masivas_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

ALTER TABLE public.actualizaciones_masivas ALTER COLUMN id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME public.actualizaciones_masivas_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 226 (class 1259 OID 16457)
-- Name: aplicaciones; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.aplicaciones (
    id bigint NOT NULL,
    paciente_id bigint NOT NULL,
    vacunador_id bigint NOT NULL,
    jornada_id bigint NOT NULL,
    biologico_id bigint NOT NULL,
    fecha_aplicacion date NOT NULL,
    tipo_dosis character varying(100) NOT NULL,
    estado_cargue character varying(30) DEFAULT 'PENDIENTE'::character varying NOT NULL,
    observaciones text,
    fecha_registro timestamp with time zone DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT chk_estado_cargue CHECK (((estado_cargue)::text = ANY ((ARRAY['PENDIENTE'::character varying, 'CARGADO'::character varying, 'OBSERVADO'::character varying])::text[])))
);


ALTER TABLE public.aplicaciones OWNER TO postgres;

--
-- TOC entry 225 (class 1259 OID 16456)
-- Name: aplicaciones_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

ALTER TABLE public.aplicaciones ALTER COLUMN id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME public.aplicaciones_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 222 (class 1259 OID 16419)
-- Name: biologicos; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.biologicos (
    id bigint NOT NULL,
    nombre_biologico character varying(150) NOT NULL,
    activo boolean DEFAULT true,
    frecha_registro timestamp with time zone DEFAULT CURRENT_TIMESTAMP
);


ALTER TABLE public.biologicos OWNER TO postgres;

--
-- TOC entry 221 (class 1259 OID 16418)
-- Name: biologicos_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

ALTER TABLE public.biologicos ALTER COLUMN id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME public.biologicos_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 232 (class 1259 OID 16525)
-- Name: historial_estados; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.historial_estados (
    id bigint NOT NULL,
    aplicacion_id bigint NOT NULL,
    usuario_id bigint NOT NULL,
    estado_anterior character varying(30) NOT NULL,
    estado_nuevo character varying(30) NOT NULL,
    motivo text,
    fecha_cambio timestamp with time zone DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT chk_estado_anterior CHECK (((estado_anterior)::text = ANY ((ARRAY['PENDIENTE'::character varying, 'CARGADO'::character varying, 'OBSERVADO'::character varying])::text[]))),
    CONSTRAINT chk_estado_nuevo CHECK (((estado_nuevo)::text = ANY ((ARRAY['PENDIENTE'::character varying, 'CARGADO'::character varying, 'OBSERVADO'::character varying])::text[])))
);


ALTER TABLE public.historial_estados OWNER TO postgres;

--
-- TOC entry 231 (class 1259 OID 16524)
-- Name: historial_estados_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

ALTER TABLE public.historial_estados ALTER COLUMN id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME public.historial_estados_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 224 (class 1259 OID 16450)
-- Name: jornadas; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.jornadas (
    id bigint NOT NULL,
    nombre_jornada character varying(150) NOT NULL,
    localidad_jornada character varying(100) NOT NULL,
    fecha_jornada date NOT NULL,
    codigo_predio character varying(50),
    fecha_registro timestamp with time zone DEFAULT CURRENT_TIMESTAMP
);


ALTER TABLE public.jornadas OWNER TO postgres;

--
-- TOC entry 223 (class 1259 OID 16449)
-- Name: jornadas_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

ALTER TABLE public.jornadas ALTER COLUMN id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME public.jornadas_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 228 (class 1259 OID 16488)
-- Name: observaciones; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.observaciones (
    id bigint NOT NULL,
    aplicacion_id bigint NOT NULL,
    descripcion text NOT NULL,
    estado character varying(30) DEFAULT 'PENDIENTE'::character varying NOT NULL,
    fecha_observacion timestamp with time zone DEFAULT CURRENT_TIMESTAMP,
    fecha_solucion timestamp with time zone,
    CONSTRAINT chk_estado_observacion CHECK (((estado)::text = ANY ((ARRAY['PENDIENTE'::character varying, 'SOLUCIONADA'::character varying])::text[])))
);


ALTER TABLE public.observaciones OWNER TO postgres;

--
-- TOC entry 227 (class 1259 OID 16487)
-- Name: observaciones_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

ALTER TABLE public.observaciones ALTER COLUMN id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME public.observaciones_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 218 (class 1259 OID 16391)
-- Name: pacientes; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.pacientes (
    id bigint NOT NULL,
    tipo_documento character varying(100) NOT NULL,
    numero_documento character varying(40) NOT NULL,
    nombre_completo character varying(150) NOT NULL,
    fecha_nacimiento date NOT NULL,
    sexo character varying(30) NOT NULL,
    genero character varying(50) NOT NULL,
    nacionalidad character varying(150) NOT NULL,
    regimen character varying(200) NOT NULL,
    eapb character varying(500) NOT NULL,
    tipo_prioridad character varying(1000) NOT NULL,
    telefono_1 character varying(15) NOT NULL,
    telefono_2 character varying(15) NOT NULL,
    direccion character varying(200) NOT NULL,
    barrio character varying(200) NOT NULL,
    localidad character varying(100) NOT NULL,
    fecha_registro timestamp with time zone DEFAULT CURRENT_TIMESTAMP
);


ALTER TABLE public.pacientes OWNER TO postgres;

--
-- TOC entry 217 (class 1259 OID 16390)
-- Name: pacientes_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

ALTER TABLE public.pacientes ALTER COLUMN id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME public.pacientes_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 230 (class 1259 OID 16504)
-- Name: usuarios_sistema; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.usuarios_sistema (
    id bigint NOT NULL,
    vacunador_id bigint,
    nombre_completo character varying(150) NOT NULL,
    correo character varying(150) NOT NULL,
    clave_hash text NOT NULL,
    rol character varying(30) DEFAULT 'VACUNADOR'::character varying NOT NULL,
    activo boolean DEFAULT true,
    fecha_registro timestamp with time zone DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT chk_rol_usuario CHECK (((rol)::text = ANY ((ARRAY['VACUNADOR'::character varying, 'ADMINISTRADOR'::character varying, 'SUPERVISOR'::character varying])::text[])))
);


ALTER TABLE public.usuarios_sistema OWNER TO postgres;

--
-- TOC entry 229 (class 1259 OID 16503)
-- Name: usuarios_sistema_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

ALTER TABLE public.usuarios_sistema ALTER COLUMN id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME public.usuarios_sistema_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 220 (class 1259 OID 16402)
-- Name: vacunadores; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.vacunadores (
    id bigint NOT NULL,
    nombre_completo character varying(150) NOT NULL,
    correo character varying(150) NOT NULL,
    activo boolean DEFAULT true,
    fecha_registro timestamp with time zone DEFAULT CURRENT_TIMESTAMP,
    numero_documento character varying(40)
);


ALTER TABLE public.vacunadores OWNER TO postgres;

--
-- TOC entry 219 (class 1259 OID 16401)
-- Name: vacunadores_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

ALTER TABLE public.vacunadores ALTER COLUMN id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME public.vacunadores_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 4834 (class 2606 OID 16558)
-- Name: actualizaciones_masivas actualizaciones_masivas_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.actualizaciones_masivas
    ADD CONSTRAINT actualizaciones_masivas_pkey PRIMARY KEY (id);


--
-- TOC entry 4822 (class 2606 OID 16466)
-- Name: aplicaciones aplicaciones_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.aplicaciones
    ADD CONSTRAINT aplicaciones_pkey PRIMARY KEY (id);


--
-- TOC entry 4816 (class 2606 OID 16427)
-- Name: biologicos biologicos_nombre_biologico_key; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.biologicos
    ADD CONSTRAINT biologicos_nombre_biologico_key UNIQUE (nombre_biologico);


--
-- TOC entry 4818 (class 2606 OID 16425)
-- Name: biologicos biologicos_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.biologicos
    ADD CONSTRAINT biologicos_pkey PRIMARY KEY (id);


--
-- TOC entry 4832 (class 2606 OID 16534)
-- Name: historial_estados historial_estados_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.historial_estados
    ADD CONSTRAINT historial_estados_pkey PRIMARY KEY (id);


--
-- TOC entry 4820 (class 2606 OID 16455)
-- Name: jornadas jornadas_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.jornadas
    ADD CONSTRAINT jornadas_pkey PRIMARY KEY (id);


--
-- TOC entry 4824 (class 2606 OID 16497)
-- Name: observaciones observaciones_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.observaciones
    ADD CONSTRAINT observaciones_pkey PRIMARY KEY (id);


--
-- TOC entry 4808 (class 2606 OID 16398)
-- Name: pacientes pacientes_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.pacientes
    ADD CONSTRAINT pacientes_pkey PRIMARY KEY (id);


--
-- TOC entry 4810 (class 2606 OID 16400)
-- Name: pacientes uq_paciente_documento; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.pacientes
    ADD CONSTRAINT uq_paciente_documento UNIQUE (tipo_documento, numero_documento);


--
-- TOC entry 4826 (class 2606 OID 16518)
-- Name: usuarios_sistema usuarios_sistema_correo_key; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.usuarios_sistema
    ADD CONSTRAINT usuarios_sistema_correo_key UNIQUE (correo);


--
-- TOC entry 4828 (class 2606 OID 16514)
-- Name: usuarios_sistema usuarios_sistema_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.usuarios_sistema
    ADD CONSTRAINT usuarios_sistema_pkey PRIMARY KEY (id);


--
-- TOC entry 4830 (class 2606 OID 16516)
-- Name: usuarios_sistema usuarios_sistema_vacunador_id_key; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.usuarios_sistema
    ADD CONSTRAINT usuarios_sistema_vacunador_id_key UNIQUE (vacunador_id);


--
-- TOC entry 4812 (class 2606 OID 16410)
-- Name: vacunadores vacunadores_correo_key; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.vacunadores
    ADD CONSTRAINT vacunadores_correo_key UNIQUE (correo);


--
-- TOC entry 4814 (class 2606 OID 16408)
-- Name: vacunadores vacunadores_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.vacunadores
    ADD CONSTRAINT vacunadores_pkey PRIMARY KEY (id);


--
-- TOC entry 4843 (class 2606 OID 16559)
-- Name: actualizaciones_masivas fk_actualizacion_usuario; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.actualizaciones_masivas
    ADD CONSTRAINT fk_actualizacion_usuario FOREIGN KEY (usuario_id) REFERENCES public.usuarios_sistema(id);


--
-- TOC entry 4835 (class 2606 OID 16482)
-- Name: aplicaciones fk_aplicacion_biologico; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.aplicaciones
    ADD CONSTRAINT fk_aplicacion_biologico FOREIGN KEY (biologico_id) REFERENCES public.biologicos(id);


--
-- TOC entry 4836 (class 2606 OID 16477)
-- Name: aplicaciones fk_aplicacion_jornada; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.aplicaciones
    ADD CONSTRAINT fk_aplicacion_jornada FOREIGN KEY (jornada_id) REFERENCES public.jornadas(id);


--
-- TOC entry 4837 (class 2606 OID 16467)
-- Name: aplicaciones fk_aplicacion_paciente; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.aplicaciones
    ADD CONSTRAINT fk_aplicacion_paciente FOREIGN KEY (paciente_id) REFERENCES public.pacientes(id);


--
-- TOC entry 4838 (class 2606 OID 16472)
-- Name: aplicaciones fk_aplicacion_vacunador; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.aplicaciones
    ADD CONSTRAINT fk_aplicacion_vacunador FOREIGN KEY (vacunador_id) REFERENCES public.vacunadores(id);


--
-- TOC entry 4841 (class 2606 OID 16535)
-- Name: historial_estados fk_historial_aplicacion; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.historial_estados
    ADD CONSTRAINT fk_historial_aplicacion FOREIGN KEY (aplicacion_id) REFERENCES public.aplicaciones(id);


--
-- TOC entry 4842 (class 2606 OID 16540)
-- Name: historial_estados fk_historial_usuario; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.historial_estados
    ADD CONSTRAINT fk_historial_usuario FOREIGN KEY (usuario_id) REFERENCES public.usuarios_sistema(id);


--
-- TOC entry 4839 (class 2606 OID 16498)
-- Name: observaciones fk_observacion_aplicacion; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.observaciones
    ADD CONSTRAINT fk_observacion_aplicacion FOREIGN KEY (aplicacion_id) REFERENCES public.aplicaciones(id);


--
-- TOC entry 4840 (class 2606 OID 16519)
-- Name: usuarios_sistema fk_usuario_vacunador; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.usuarios_sistema
    ADD CONSTRAINT fk_usuario_vacunador FOREIGN KEY (vacunador_id) REFERENCES public.vacunadores(id);


-- Completed on 2026-11-19 12:24:53

--
-- PostgreSQL database dump complete
--

\unrestrict hbOf4xpV811iKRIGoldL4oIZQ8SUOEGYA5M74qUkL8HkTtIJHoQNBFsrYf2pbO2

