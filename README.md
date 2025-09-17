# ETL Pipeline - Tekken EVO Results 2005-2024

Este proyecto procesa y analiza los datos de resultados de torneos de Tekken en los eventos EVO desde 2005 hasta 2024.

## 📊 Descripción del Dataset

El dataset contiene información detallada sobre partidos de torneos de Tekken en EVO, incluyendo:

- **Jugadores**: Nombres, equipos, países de origen
- **Personajes**: Personajes utilizados por cada jugador
- **Resultados**: Puntajes y ganadores de cada partido
- **Torneos**: Información sobre años, juegos y rondas
- **Condiciones especiales**: Resets, cambios de personaje, etc.

### Columnas del Dataset

| Columna | Descripción |
|---------|-------------|
| `evo_year_series` | Año y serie del evento EVO |
| `game` | Versión del juego Tekken |
| `tournament_round` | Ronda del torneo |
| `format` | Formato del match (FT2, FT3, etc.) |
| `p1`, `p2` | Nombres de los jugadores |
| `p1_score`, `p2_score` | Puntajes de cada jugador |
| `p1_char`, `p2_char` | Personajes utilizados |
| `p1_team`, `p2_team` | Equipos/sponsors |
| `p1_country`, `p2_country` | Países de origen |
| `winner` | Ganador del match |
| `special_condition` | Condiciones especiales del match |

## 🚀 Cómo usar

### 1. Instalación de dependencias

```bash
pip install -r requirements_tekken.txt
```

### 2. Ejecutar el ETL completo

```bash
python main_tekken_evo.py
```

### 3. Análisis rápido (opcional)

```bash
python main_tekken_evo.py --quick
```

## 📁 Estructura del Proyecto

```
EVODataset/
├── main_tekken_evo.py          # Script principal del ETL
├── config/
│   └── config.py               # Configuración del proyecto
├── sources/
│   ├── tekken_evo_source.py    # Manejo de fuentes de datos
│   └── Tekken EVO Results 2005-2024.csv  # Dataset original
├── Extract/
│   └── tekken_evo_extract.py   # Extracción de datos
├── transform/
│   └── tekken_evo_transform.py # Transformación y limpieza
├── load/
│   └── tekken_evo_load.py      # Carga y exportación
└── requirements_tekken.txt     # Dependencias del proyecto
```

## 🔄 Pipeline ETL

### 1. Extract (Extracción)
- Lee el archivo CSV de resultados de Tekken EVO
- Normaliza nombres de columnas
- Valida estructura de datos

### 2. Transform (Transformación)
- **Separación de años y series**: Extrae año y tipo de evento
- **Limpieza de nombres**: Normaliza nombres de jugadores
- **Normalización de personajes**: Maneja múltiples personajes y cambios
- **Códigos de países**: Estandariza códigos de países
- **Validación de puntajes**: Convierte y valida scores numéricos
- **Filtrado**: Elimina registros inválidos y duplicados

### 3. Load (Carga)
- Exporta datos limpios en múltiples formatos:
  - CSV limpio
  - Parquet (comprimido)
  - JSON con estadísticas
  - Reporte de datos en texto

## 📈 Salidas del Pipeline

El pipeline genera varios archivos:

- `tekken-evo-results.cleaned.csv` - Dataset limpio principal
- `tekken-evo-results.cleaned.parquet` - Versión comprimida
- `tekken-evo-results.cleaned_stats.json` - Estadísticas del dataset
- `tekken-evo-results.cleaned_report.txt` - Reporte detallado

## 🎮 Análisis Disponibles

El dataset procesado permite analizar:

- **Evolución temporal**: Cambios en el meta de personajes por año
- **Geografía competitiva**: Distribución de jugadores por país
- **Análisis de personajes**: Personajes más utilizados y exitosos
- **Formato de torneos**: Análisis de estructuras de eliminatorias
- **Jugadores históricos**: Trayectorias de jugadores a lo largo del tiempo

## 🛠️ Configuración

La configuración se encuentra en `config/config.py`:

```python
# Juegos válidos a procesar
VALID_GAMES = {"Tekken 5", "Tekken 6", "Tekken 7", "Tekken 8"}

# Series de eventos válidas
VALID_SERIES = {"Championship", "Japan"}

# Rutas de archivos
INPUT_FILE = "sources/Tekken EVO Results 2005-2024.csv"
OUTPUT_FILE = "sources/tekken-evo-results.cleaned.csv"
```

## 📋 Requisitos del Sistema

- Python 3.8+
- pandas
- numpy
- pyarrow (para Parquet)

## 🤝 Contribuir

Para contribuir al proyecto:

1. Fork el repositorio
2. Crea una rama para tu feature
3. Implementa cambios
4. Ejecuta tests
5. Envía pull request

## 📝 Licencia

Este proyecto está bajo licencia MIT. Ver archivo LICENSE para detalles.

---

**Autor**: Desarrollado para análisis de datos de la comunidad de Tekken