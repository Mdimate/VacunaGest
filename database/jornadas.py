def obtener_o_crear_jornada(cursor, datos):

    nombre_jornada = datos["nombre_jornada"].strip()
    localidad_jornada = datos["localidad_jornada"].strip()
    fecha_jornada = datos["fecha_jornada"]
    codigo_predio = datos["codigo_predio"].strip()

    if not all([
        nombre_jornada,
        localidad_jornada,
        fecha_jornada,
        codigo_predio
    ]):
        raise ValueError(
            "Todos los campos de la jornada son obligatorios."
        )

    # Buscar si la jornada ya existe
    cursor.execute("""
        SELECT id
        FROM dbo.jornadas WITH (UPDLOCK, HOLDLOCK)
        WHERE nombre_jornada = ?
        AND localidad_jornada = ?
        AND fecha_jornada = ?
        AND codigo_predio = ?
    """, (
        nombre_jornada,
        localidad_jornada,
        fecha_jornada,
        codigo_predio
    ))

    jornada = cursor.fetchone()

    if jornada:
        return jornada[0]

    # Crear la jornada si no existe
    cursor.execute("""
        INSERT INTO dbo.jornadas (
            nombre_jornada,
            localidad_jornada,
            fecha_jornada,
            codigo_predio
        )
        OUTPUT INSERTED.id
        VALUES (?, ?, ?, ?)
    """, (
        nombre_jornada,
        localidad_jornada,
        fecha_jornada,
        codigo_predio
    ))

    return cursor.fetchone()[0]