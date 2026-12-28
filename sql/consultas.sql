-- Las horas se guardan en UTC. Para verlas en hora de Málaga:
--   hora_captura AT TIME ZONE 'Europe/Madrid'

-- 1. ¿Cuántas plazas libres hay de media en cada aparcamiento a cada hora del día?
SELECT lectura.id_aparcamiento,
    COALESCE(A.nombre, lectura.id_aparcamiento) AS nombre,
    EXTRACT(HOUR FROM hora_captura AT TIME ZONE 'Europe/Madrid') AS hora,
    ROUND(AVG(plazas_libres), 2) AS media_plazas_libres
FROM lectura JOIN aparcamiento as A ON lectura.id_aparcamiento = A.id
GROUP BY lectura.id_aparcamiento, A.nombre, hora
ORDER BY lectura.id_aparcamiento, hora;

-- 2. ¿A qué hora suele estar más lleno cada aparcamiento?
WITH medias_por_hora AS (
    SELECT lectura.id_aparcamiento,
        COALESCE(A.nombre, lectura.id_aparcamiento) AS nombre,
        EXTRACT(HOUR FROM hora_captura AT TIME ZONE 'Europe/Madrid') AS hora,
        AVG(plazas_libres) AS media_plazas_libres
    FROM lectura JOIN aparcamiento AS A ON lectura.id_aparcamiento = A.id
    GROUP BY lectura.id_aparcamiento, A.nombre, hora
),
minimas_por_aparcamiento AS (
    SELECT id_aparcamiento,
        MIN(media_plazas_libres) AS minima_media
    FROM medias_por_hora
    GROUP BY id_aparcamiento
)
SELECT M.id_aparcamiento,
    M.nombre,
    M.hora,
    ROUND(M.media_plazas_libres, 2) AS media_plazas_libres
FROM medias_por_hora AS M
JOIN minimas_por_aparcamiento AS Minima
    ON M.id_aparcamiento = Minima.id_aparcamiento
   AND M.media_plazas_libres = Minima.minima_media
ORDER BY M.id_aparcamiento, M.hora;

-- 3. ¿Cambia la media de plazas libres entre laborables y fines de semana?

SELECT lectura.id_aparcamiento,
    COALESCE(A.nombre, lectura.id_aparcamiento) AS nombre,
    CASE WHEN EXTRACT(ISODOW FROM hora_captura AT TIME ZONE 'Europe/Madrid') IN (6, 7)
         THEN 'fin de semana'
         ELSE 'laborable'
    END AS tipo_dia,
    ROUND(AVG(plazas_libres), 2) AS media_plazas_libres
FROM lectura JOIN aparcamiento AS A ON lectura.id_aparcamiento = A.id
GROUP BY lectura.id_aparcamiento, A.nombre, tipo_dia
ORDER BY lectura.id_aparcamiento, tipo_dia;

-- 4. ¿Cuántas ejecuciones ha habido cada día, cuántas fallaron y cuántas lecturas nuevas guardaron?

SELECT CAST(hora_ejecucion AT TIME ZONE 'Europe/Madrid' AS DATE) AS dia,
    COUNT(*) AS ejecuciones,
    COUNT(error) AS fallos,
    SUM(lecturas_nuevas) AS lecturas_nuevas
FROM ejecucion
GROUP BY dia
ORDER BY dia;

