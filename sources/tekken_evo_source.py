# sources/tekken_evo_source.py
from pathlib import Path
from typing import Optional

class TekkenEvoSource:
    """
    Clase para gestionar la fuente de datos de Tekken EVO Results.
    """
    
    def __init__(self, csv_path: Path):
        self.csv_path = Path(csv_path)
    
    @classmethod
    def default(cls) -> 'TekkenEvoSource':
        """
        Instancia con ruta por defecto usando la configuración.
        """
        try:
            from config.config import Config
            return cls(Config.INPUT_FILE)
        except ImportError:
            # Fallback si no se puede importar Config
            base_path = Path(__file__).parent
            return cls(base_path / "Tekken EVO Results 2005-2024.csv")
    
    def exists(self) -> bool:
        """
        Verifica si el archivo CSV existe.
        """
        return self.csv_path.exists() and self.csv_path.is_file()
    
    def get_info(self) -> dict:
        """
        Retorna información básica del archivo.
        """
        if not self.exists():
            return {"error": "Archivo no encontrado"}
        
        stat = self.csv_path.stat()
        return {
            "path": str(self.csv_path),
            "size_mb": round(stat.st_size / (1024 * 1024), 2),
            "exists": True
        }
    
    def __str__(self) -> str:
        return f"TekkenEvoSource(path={self.csv_path})"