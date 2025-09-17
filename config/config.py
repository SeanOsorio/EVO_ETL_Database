# config/config.py
from pathlib import Path

class Config:
    """
    Configuración central del proyecto.
    Ajusta rutas si cambias la estructura.
    """
    # Raíz del proyecto (ajústala si no coincide)
    ROOT = Path("C:/Users/seano/OneDrive/Documentos/ProyectosPython/EVODataset").resolve()

    # Rutas de entrada/salida
    SOURCES_DIR = ROOT / "sources"
    INPUT_FILE = SOURCES_DIR / "Tekken EVO Results 2005-2024.csv"
    OUTPUT_FILE = SOURCES_DIR / "tekken-evo-results.cleaned.csv"

    # Parámetros de transformación para Tekken EVO
    # Filtrar por series/eventos válidos
    VALID_SERIES = {"Championship", "Japan"}  # Tipos de eventos EVO
    VALID_GAMES = {"Tekken 5", "Tekken 5 DR", "Tekken 6", "Tekken Tag Tournament 2", "Tekken 7", "Tekken 8"}

    # Columnas esperadas del CSV de Tekken EVO
    DEFAULT_COLUMNS = [
        "evo_year_series", "game", "tournament_round", "format", 
        "p1", "p1_score", "p1_char", "p1_team", "p1_country",
        "p2", "p2_score", "p2_char", "p2_team", "p2_country",
        "winner", "special_condition"
    ]
