# Aparcamientos de Málaga

Programa en Python que recoge las plazas libres de los aparcamientos municipales de Málaga y las guarda en PostgreSQL. Con ese histórico, las consultas de [`sql/consultas.sql`](sql/consultas.sql) muestran, por ejemplo, a qué hora se llena cada aparcamiento.

## Cómo arrancarlo con Docker

Solo necesitas Docker, sin instalar Python ni PostgreSQL.

1. Crea en esta carpeta un fichero `.env` con una contraseña de solo letras y números para la base de datos:

   ```
   POSTGRES_PASSWORD=la_que_elijas
   ```

2. Arranca la base de datos y el programa:

   ```powershell
   docker compose up --build
   ```

El programa crea las tablas, guarda una lectura de cada aparcamiento, la muestra y termina. La base de datos sigue en marcha hasta que pulses `Ctrl+C`.

Para guardar más lecturas en otro momento:

```powershell
docker compose run --rm aparcamientos
```

Se guarda como máximo una lectura por aparcamiento y hora. Los datos se conservan en un volumen aunque ejecutes `docker compose down`.

## Cómo arrancarlo en Windows sin Docker

Necesitas Python 3.12 o posterior y un PostgreSQL con una base de datos llamada `aparcamientos`. Indica la conexión en el fichero `.env`:

```
DATABASE_URL=postgresql://postgres:tu_contraseña@localhost:5432/aparcamientos
```

Después, abre PowerShell en esta carpeta:

```powershell
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python -m aparcamientos
```

## Datos

Fuente: [Ayuntamiento de Málaga, datos abiertos](https://datosabiertos.malaga.eu/en/dataset/ocupacion-aparcamientos-publicos-municipales/resource/0dcf7abd-26b4-42c8-af19-4992f1ee60c6), con licencia CC BY 4.0.
