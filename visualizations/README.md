# 📊 Visualizaciones de Tekken EVO

Este directorio contiene todas las herramientas y scripts para generar visualizaciones de los datos de Tekken EVO usando **Seaborn** y **Matplotlib**.

## 🎨 Gráficas Disponibles

### 1. 🌍 Distribución de Países Participantes
- **Archivo**: `country_distribution.png`
- **Descripción**: Gráfico de barras horizontales que muestra los países con más participaciones en torneos EVO
- **Insights**: 
  - Corea del Sur (KR) y Estados Unidos (US) dominan la participación
  - Japón (JP) mantiene una presencia constante
  - Pakistán (PK) emerge como potencia regional

### 2. 📈 Evolución de Juegos por Año
- **Archivo**: `games_evolution.png`
- **Descripción**: Gráfico de área apilada que muestra la evolución de diferentes juegos de Tekken en EVO
- **Insights**:
  - Tekken 7 tiene la mayor presencia en torneos recientes
  - Transición clara entre generaciones de juegos
  - Picos de actividad en años específicos

### 3. ⚔️ Análisis de Personajes
- **Archivo**: `character_usage.png`
- **Descripción**: Doble gráfico mostrando uso de personajes y win rates
- **Insights**:
  - Personajes más populares vs. más efectivos
  - Meta de personajes a lo largo del tiempo
  - Análisis de balance competitivo

## 🚀 Cómo Usar

### Generar Todas las Gráficas
```bash
python visualizations/generate_plots.py
```

### Modo Interactivo
```bash
python visualizations/interactive_plots.py
```

### Uso Programático
```python
from visualizations import TekkenEvoVisualizer
from config.config import Config

# Crear visualizador
visualizer = TekkenEvoVisualizer(Config.OUTPUT_FILE)

# Generar gráfica específica
visualizer.plot_country_distribution()

# Generar todas las gráficas
visualizer.generate_all_plots()
```

## 📁 Estructura del Módulo

```
visualizations/
├── __init__.py                    # Módulo Python
├── tekken_evo_plots.py           # Clase principal de visualización
├── generate_plots.py             # Script para generar todas las gráficas
├── interactive_plots.py          # Script interactivo
├── README.md                     # Esta documentación
└── plots/                        # Directorio de salida
    ├── country_distribution.png
    ├── games_evolution.png
    └── character_usage.png
```

## 🎨 Personalización

### Cambiar Paletas de Colores
```python
visualizer.color_palettes = {
    'countries': 'Set3',      # Países
    'games': 'viridis',       # Juegos
    'characters': 'tab20',    # Personajes
    'years': 'coolwarm'       # Años
}
```

### Modificar Tamaño de Figuras
```python
# En tekken_evo_plots.py
plt.rcParams.update({
    'figure.figsize': (15, 10),  # Cambiar tamaño
    'font.size': 12,            # Cambiar fuente
})
```

### Filtros de Datos
```python
# Filtrar por año específico
df_filtered = visualizer.df[visualizer.df['year'] >= 2015]

# Filtrar por juego específico  
df_tekken7 = visualizer.df[visualizer.df['game'] == 'Tekken 7']
```

## 📊 Estadísticas de Ejemplo

Basado en el dataset actual (210 partidos):
- **Países únicos**: 11
- **Juegos únicos**: 6 (Tekken 5, 5 DR, 6, Tag 2, 7, 8)
- **Años cubiertos**: 2005-2024
- **País dominante**: Corea del Sur (KR)
- **Juego más frecuente**: Tekken 7

## 🔧 Dependencias

```bash
pip install pandas matplotlib seaborn numpy
```

## 💡 Ideas para Futuras Visualizaciones

- **Heatmap** de enfrentamientos entre países
- **Timeline** de campeonatos por jugador
- **Red graph** de rivalidades entre jugadores
- **Análisis temporal** de meta de personajes
- **Correlaciones** entre personajes y países
- **Distribución geográfica** en mapas interactivos

## 🐛 Resolución de Problemas

### Error de importación
```bash
# Asegúrate de estar en el directorio raíz del proyecto
cd EVODataset
python visualizations/generate_plots.py
```

### Gráficas no se muestran
```python
# Agregar al final de cada plot
plt.show()
```

### Problemas de memoria con datasets grandes
```python
# Usar muestreo
df_sample = df.sample(n=1000)
```

## 📝 Contribuir

Para agregar nuevas visualizaciones:

1. Crear nueva función en `TekkenEvoVisualizer`
2. Seguir el patrón de las funciones existentes
3. Documentar la nueva visualización
4. Agregar tests si es necesario

---

**Autor**: SeanOsorio  
**Versión**: 1.0.0  
**Última actualización**: Septiembre 2025