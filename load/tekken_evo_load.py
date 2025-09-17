# load/tekken_evo_load.py
import pandas as pd
from pathlib import Path
from typing import Dict, Any, Optional
import json

class TekkenEvoLoader:
    """
    Carga datos procesados de Tekken EVO con funcionalidades específicas:
    - Exportación a CSV y Parquet
    - Generación de reportes de estadísticas
    - Exportación de metadatos
    - Validación de datos antes de guardar
    """

    def __init__(self, out_path: Path):
        self.out_path = Path(out_path)
        self.base_name = self.out_path.stem
        self.out_dir = self.out_path.parent

    def to_csv(self, df: pd.DataFrame, index: bool = False) -> Path:
        """
        Guarda el DataFrame como CSV.
        """
        self.out_dir.mkdir(parents=True, exist_ok=True)
        df.to_csv(self.out_path, index=index)
        return self.out_path

    def to_parquet(self, df: pd.DataFrame, compression: str = "snappy") -> Path:
        """
        Guarda el DataFrame como Parquet (requiere pyarrow).
        """
        self.out_dir.mkdir(parents=True, exist_ok=True)
        parquet_path = self.out_path.with_suffix(".parquet")
        
        try:
            df.to_parquet(parquet_path, compression=compression, index=False)
            return parquet_path
        except ImportError:
            print("PyArrow no está instalado. Instalando...")
            import subprocess
            subprocess.check_call(["pip", "install", "pyarrow"])
            df.to_parquet(parquet_path, compression=compression, index=False)
            return parquet_path

    def save_complete_dataset(self, 
                            df: pd.DataFrame, 
                            stats: Optional[Dict[str, Any]] = None,
                            save_formats: list = ['csv', 'parquet', 'json']) -> Dict[str, Path]:
        """
        Guarda el dataset en múltiples formatos y genera archivos adicionales.
        """
        results = {}
        
        # Crear directorio si no existe
        self.out_dir.mkdir(parents=True, exist_ok=True)
        
        # Guardar en CSV
        if 'csv' in save_formats:
            csv_path = self.to_csv(df)
            results['csv'] = csv_path
            print(f"✓ Dataset guardado en CSV: {csv_path}")
        
        # Guardar en Parquet
        if 'parquet' in save_formats:
            try:
                parquet_path = self.to_parquet(df)
                results['parquet'] = parquet_path
                print(f"✓ Dataset guardado en Parquet: {parquet_path}")
            except Exception as e:
                print(f"⚠ No se pudo guardar en Parquet: {e}")
        
        # Guardar estadísticas como JSON
        if 'json' in save_formats and stats:
            stats_path = self._save_stats(stats)
            results['stats'] = stats_path
            print(f"✓ Estadísticas guardadas: {stats_path}")
        
        # Guardar reporte de datos
        if 'report' in save_formats:
            report_path = self._save_data_report(df)
            results['report'] = report_path
            print(f"✓ Reporte de datos guardado: {report_path}")
        
        return results

    def _save_stats(self, stats: Dict[str, Any]) -> Path:
        """
        Guarda las estadísticas en formato JSON.
        """
        stats_path = self.out_dir / f"{self.base_name}_stats.json"
        
        # Convertir tipos no serializables
        serializable_stats = self._make_json_serializable(stats)
        
        with open(stats_path, 'w', encoding='utf-8') as f:
            json.dump(serializable_stats, f, indent=2, ensure_ascii=False)
        
        return stats_path

    def _save_data_report(self, df: pd.DataFrame) -> Path:
        """
        Genera y guarda un reporte detallado del dataset.
        """
        report_path = self.out_dir / f"{self.base_name}_report.txt"
        
        with open(report_path, 'w', encoding='utf-8') as f:
            f.write("REPORTE DEL DATASET TEKKEN EVO\n")
            f.write("=" * 50 + "\n\n")
            
            # Información general
            f.write(f"Total de registros: {len(df)}\n")
            f.write(f"Total de columnas: {len(df.columns)}\n")
            f.write(f"Memoria utilizada: {df.memory_usage(deep=True).sum() / 1024**2:.2f} MB\n\n")
            
            # Información de columnas
            f.write("INFORMACIÓN DE COLUMNAS:\n")
            f.write("-" * 30 + "\n")
            for col in df.columns:
                null_count = df[col].isnull().sum()
                null_pct = (null_count / len(df)) * 100
                f.write(f"{col}: {df[col].dtype}, {null_count} nulos ({null_pct:.1f}%)\n")
            
            f.write("\n")
            
            # Top valores para columnas categóricas
            categorical_cols = ['game', 'tournament_round', 'p1_country', 'p2_country']
            for col in categorical_cols:
                if col in df.columns:
                    f.write(f"TOP 10 - {col.upper()}:\n")
                    f.write("-" * 20 + "\n")
                    top_values = df[col].value_counts().head(10)
                    for value, count in top_values.items():
                        f.write(f"  {value}: {count}\n")
                    f.write("\n")
        
        return report_path

    def _make_json_serializable(self, obj):
        """
        Convierte objetos no serializables a tipos compatibles con JSON.
        """
        if isinstance(obj, dict):
            return {k: self._make_json_serializable(v) for k, v in obj.items()}
        elif isinstance(obj, (list, tuple)):
            return [self._make_json_serializable(item) for item in obj]
        elif hasattr(obj, 'item'):  # numpy types
            return obj.item()
        elif hasattr(obj, 'tolist'):  # numpy arrays
            return obj.tolist()
        else:
            return obj

    def validate_before_save(self, df: pd.DataFrame) -> Dict[str, Any]:
        """
        Valida el DataFrame antes de guardarlo.
        """
        validation_results = {
            'is_valid': True,
            'warnings': [],
            'errors': []
        }
        
        # Verificar que no esté vacío
        if len(df) == 0:
            validation_results['errors'].append("El DataFrame está vacío")
            validation_results['is_valid'] = False
        
        # Verificar columnas críticas
        critical_columns = ['p1', 'p2', 'game', 'year']
        for col in critical_columns:
            if col in df.columns:
                null_count = df[col].isnull().sum()
                if null_count > 0:
                    pct = (null_count / len(df)) * 100
                    if pct > 10:  # Más del 10% de nulos es crítico
                        validation_results['errors'].append(
                            f"Columna '{col}' tiene {pct:.1f}% de valores nulos"
                        )
                        validation_results['is_valid'] = False
                    else:
                        validation_results['warnings'].append(
                            f"Columna '{col}' tiene {pct:.1f}% de valores nulos"
                        )
        
        # Verificar años válidos
        if 'year' in df.columns:
            min_year = df['year'].min()
            max_year = df['year'].max()
            if min_year < 2000 or max_year > 2030:
                validation_results['warnings'].append(
                    f"Años fuera del rango esperado: {min_year}-{max_year}"
                )
        
        return validation_results