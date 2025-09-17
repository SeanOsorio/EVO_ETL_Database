# Extract/tekken_evo_extract.py
import pandas as pd
from typing import List
from pathlib import Path

class TekkenEvoExtractor:
    """
    Extrae datos del CSV de Tekken EVO Results 2005-2024.
    Maneja archivos con encabezado y normaliza nombres de columnas.
    """

    def __init__(self, csv_path: Path, columns: List[str]):
        self.csv_path = Path(csv_path)
        self.columns = columns

    def extract(self) -> pd.DataFrame:
        """
        Extrae los datos del CSV de Tekken EVO y normaliza las columnas.
        """
        if not self.csv_path.exists():
            raise FileNotFoundError(f"No se encontró el archivo: {self.csv_path}")

        try:
            # Leer CSV con encabezado (el archivo de Tekken EVO lo tiene)
            df = pd.read_csv(self.csv_path)
            
            # Normalizar nombres de columnas (remover espacios, convertir a snake_case)
            df.columns = [self._normalize_column_name(col) for col in df.columns]
            
            # Verificar que tenemos las columnas esperadas
            expected_cols = len(self.columns)
            actual_cols = len(df.columns)
            
            if actual_cols != expected_cols:
                print(f"Advertencia: Se esperaban {expected_cols} columnas, pero se encontraron {actual_cols}")
                print(f"Columnas encontradas: {list(df.columns)}")
            
            # Asegurar que el DataFrame tenga las columnas esperadas
            for i, col in enumerate(self.columns):
                if i < len(df.columns):
                    # Renombrar columnas existentes
                    old_name = df.columns[i]
                    df.rename(columns={old_name: col}, inplace=True)
                else:
                    # Agregar columnas faltantes con valores NaN
                    df[col] = pd.NA
            
            # Mantener solo las columnas esperadas en el orden correcto
            df = df[self.columns]
            
            return df
            
        except Exception as e:
            raise RuntimeError(f"Error al leer el archivo CSV: {str(e)}")

    def _normalize_column_name(self, col_name: str) -> str:
        """
        Normaliza nombres de columnas: minúsculas, espacios a guiones bajos.
        """
        return col_name.lower().replace(' ', '_').replace('+', '_').replace('-', '_')

    def get_basic_info(self) -> dict:
        """
        Retorna información básica del dataset sin cargarlo completamente.
        """
        if not self.csv_path.exists():
            return {"error": "Archivo no encontrado"}
        
        try:
            # Leer solo las primeras filas para obtener info básica
            sample_df = pd.read_csv(self.csv_path, nrows=5)
            
            return {
                "total_columns": len(sample_df.columns),
                "column_names": list(sample_df.columns),
                "file_path": str(self.csv_path),
                "sample_data": sample_df.head(3).to_dict('records')
            }
        except Exception as e:
            return {"error": f"Error al leer archivo: {str(e)}"}