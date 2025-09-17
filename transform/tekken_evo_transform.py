# transform/tekken_evo_transform.py
import pandas as pd
from typing import Optional, Set, Dict, Any
import re

class TekkenEvoTransformer:
    """
    Limpieza y transformación específica para datos de Tekken EVO:
    - Normaliza nombres de jugadores, personajes y equipos
    - Valida y limpia datos de torneos
    - Separa información de años y series
    - Maneja condiciones especiales (resets, cambios de personaje)
    - Elimina duplicados y datos inconsistentes
    """

    def __init__(self, 
                 valid_series: Optional[Set[str]] = None,
                 valid_games: Optional[Set[str]] = None):
        try:
            from config.config import Config
            self.valid_series = valid_series or Config.VALID_SERIES
            self.valid_games = valid_games or Config.VALID_GAMES
        except Exception:
            self.valid_series = valid_series or {"Championship", "Japan"}
            self.valid_games = valid_games or {"Tekken 5", "Tekken 6", "Tekken 7", "Tekken 8"}

    def clean(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Aplica todas las transformaciones de limpieza al DataFrame.
        """
        df_clean = df.copy()
        
        # Preparación inicial
        df_clean = self._prepare_columns(df_clean)
        
        # Separar año y serie
        df_clean = self._extract_year_and_series(df_clean)
        
        # Limpiar nombres y datos
        df_clean = self._clean_player_data(df_clean)
        df_clean = self._clean_character_data(df_clean)
        df_clean = self._clean_team_data(df_clean)
        df_clean = self._clean_country_data(df_clean)
        
        # Validar y filtrar datos
        df_clean = self._validate_scores(df_clean)
        df_clean = self._filter_valid_games(df_clean)
        
        # Limpiar condiciones especiales
        df_clean = self._clean_special_conditions(df_clean)
        
        # Eliminar duplicados y filas problemáticas
        df_clean = self._remove_duplicates(df_clean)
        df_clean = self._remove_invalid_rows(df_clean)
        
        return df_clean

    def _prepare_columns(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Prepara las columnas base del DataFrame.
        """
        # Asegurar que todas las columnas existen
        expected_cols = [
            "evo_year_series", "game", "tournament_round", "format",
            "p1", "p1_score", "p1_char", "p1_team", "p1_country",
            "p2", "p2_score", "p2_char", "p2_team", "p2_country",
            "winner", "special_condition"
        ]
        
        for col in expected_cols:
            if col not in df.columns:
                df[col] = pd.NA
        
        return df[expected_cols]

    def _extract_year_and_series(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Extrae el año y la serie del campo evo_year_series.
        """
        df = df.copy()
        
        # Extraer año y serie
        df['year'] = df['evo_year_series'].str.extract(r'(\d{4})')
        df['series'] = df['evo_year_series'].str.replace(r'\d{4}', '', regex=True).str.strip()
        
        # Convertir año a entero
        df['year'] = pd.to_numeric(df['year'], errors='coerce')
        
        return df

    def _clean_player_data(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Limpia los nombres de jugadores.
        """
        df = df.copy()
        
        # Limpiar nombres de jugadores
        for col in ['p1', 'p2', 'winner']:
            if col in df.columns:
                df[col] = df[col].astype(str).str.strip()
                df[col] = df[col].replace('nan', pd.NA)
                df[col] = df[col].replace('None', pd.NA)
        
        return df

    def _clean_character_data(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Limpia y normaliza datos de personajes.
        """
        df = df.copy()
        
        for col in ['p1_char', 'p2_char']:
            if col in df.columns:
                # Limpiar espacios y valores nulos
                df[col] = df[col].astype(str).str.strip()
                df[col] = df[col].replace('nan', pd.NA)
                df[col] = df[col].replace('None', pd.NA)
                
                # Separar múltiples personajes con "/"
                # Mantener el formato original pero limpiar espacios extra
                df[col] = df[col].str.replace(r'\s*/\s*', '/', regex=True)
        
        return df

    def _clean_team_data(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Limpia datos de equipos/sponsors.
        """
        df = df.copy()
        
        for col in ['p1_team', 'p2_team']:
            if col in df.columns:
                df[col] = df[col].astype(str).str.strip()
                df[col] = df[col].replace('nan', pd.NA)
                df[col] = df[col].replace('None', pd.NA)
        
        return df

    def _clean_country_data(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Normaliza códigos de países.
        """
        df = df.copy()
        
        # Mapeo de códigos de países comunes
        country_mapping = {
            'US': 'US', 'USA': 'US',
            'JP': 'JP', 'Japan': 'JP',
            'KR': 'KR', 'Korea': 'KR', 'South Korea': 'KR',
            'UK': 'UK', 'United Kingdom': 'UK',
            'FR': 'FR', 'France': 'FR',
            'PK': 'PK', 'Pakistan': 'PK',
            'TH': 'TH', 'Thailand': 'TH',
            'PH': 'PH', 'Philippines': 'PH',
            'SA': 'SA', 'Saudi Arabia': 'SA',
            'BH': 'BH', 'Bahrain': 'BH',
            'PR': 'PR', 'Puerto Rico': 'PR'
        }
        
        for col in ['p1_country', 'p2_country']:
            if col in df.columns:
                df[col] = df[col].astype(str).str.strip().str.upper()
                df[col] = df[col].replace('NAN', pd.NA)
                df[col] = df[col].replace('NONE', pd.NA)
                df[col] = df[col].map(country_mapping).fillna(df[col])
        
        return df

    def _validate_scores(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Valida y limpia los puntajes de los partidos.
        """
        df = df.copy()
        
        # Convertir puntajes a numérico
        for col in ['p1_score', 'p2_score']:
            if col in df.columns:
                df[col] = pd.to_numeric(df[col], errors='coerce')
        
        return df

    def _filter_valid_games(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Filtra solo los juegos válidos de Tekken.
        """
        if 'game' in df.columns and self.valid_games:
            df = df[df['game'].isin(self.valid_games)]
        
        return df

    def _clean_special_conditions(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Limpia y normaliza condiciones especiales.
        """
        df = df.copy()
        
        if 'special_condition' in df.columns:
            df['special_condition'] = df['special_condition'].astype(str).str.strip()
            df['special_condition'] = df['special_condition'].replace('nan', pd.NA)
            df['special_condition'] = df['special_condition'].replace('None', pd.NA)
            
            # Normalizar condiciones comunes
            condition_mapping = {
                'Character Switch': 'Character Switch',
                'Reset': 'Reset',
                'Tag Format': 'Tag Format'
            }
            
            df['special_condition'] = df['special_condition'].map(condition_mapping).fillna(df['special_condition'])
        
        return df

    def _remove_duplicates(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Elimina filas duplicadas basándose en combinaciones únicas.
        """
        # Considerar duplicados basándose en año, juego, ronda, jugadores
        subset_cols = ['year', 'game', 'tournament_round', 'p1', 'p2']
        available_cols = [col for col in subset_cols if col in df.columns]
        
        if available_cols:
            df = df.drop_duplicates(subset=available_cols, keep='first')
        
        return df

    def _remove_invalid_rows(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Elimina filas con datos críticos faltantes.
        """
        # Eliminar filas sin jugadores
        if 'p1' in df.columns and 'p2' in df.columns:
            df = df.dropna(subset=['p1', 'p2'])
        
        # Eliminar filas sin año o juego
        if 'year' in df.columns:
            df = df.dropna(subset=['year'])
        
        if 'game' in df.columns:
            df = df.dropna(subset=['game'])
        
        return df

    def get_summary_stats(self, df: pd.DataFrame) -> Dict[str, Any]:
        """
        Genera estadísticas resumen del dataset limpio.
        """
        stats = {}
        
        if 'year' in df.columns:
            stats['years_covered'] = {
                'min': int(df['year'].min()),
                'max': int(df['year'].max()),
                'unique_count': df['year'].nunique()
            }
        
        if 'game' in df.columns:
            stats['games'] = df['game'].value_counts().to_dict()
        
        if 'p1_country' in df.columns and 'p2_country' in df.columns:
            all_countries = pd.concat([df['p1_country'], df['p2_country']])
            stats['countries'] = all_countries.value_counts().head(10).to_dict()
        
        stats['total_matches'] = len(df)
        
        return stats