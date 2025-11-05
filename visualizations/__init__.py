# visualizations/__init__.py
"""
Módulo de visualizaciones para el proyecto Tekken EVO ETL.

Este módulo contiene herramientas para generar gráficas y análisis visuales
de los datos de torneos de Tekken EVO usando Seaborn y Matplotlib.
"""

from .tekken_evo_plots import TekkenEvoVisualizer

__version__ = "1.0.0"
__author__ = "SeanOsorio"

__all__ = ["TekkenEvoVisualizer"]