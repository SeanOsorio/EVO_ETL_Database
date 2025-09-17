# main_tekken_evo.py
"""
ETL Pipeline para Tekken EVO Results 2005-2024

Este script procesa los datos de resultados de torneos de Tekken EVO desde 2005 hasta 2024,
aplicando limpieza, transformación y carga de datos.
"""

from config.config import Config
from sources.tekken_evo_source import TekkenEvoSource
from Extract.tekken_evo_extract import TekkenEvoExtractor
from transform.tekken_evo_transform import TekkenEvoTransformer
from load.tekken_evo_load import TekkenEvoLoader
import sys
from pathlib import Path

def main():
    """
    Función principal que ejecuta el pipeline ETL completo para Tekken EVO.
    """
    print("🎮 INICIANDO ETL PIPELINE PARA TEKKEN EVO RESULTS")
    print("=" * 55)
    
    try:
        # 1. SOURCE - Verificar fuente de datos
        print("\n📁 VERIFICANDO FUENTE DE DATOS...")
        src = TekkenEvoSource.default()
        
        if not src.exists():
            print(f"❌ ERROR: Archivo fuente no encontrado: {src.csv_path}")
            print("   Por favor, asegúrate de que el archivo 'Tekken EVO Results 2005-2024.csv'")
            print("   esté en el directorio 'sources/'")
            sys.exit(1)
        
        info = src.get_info()
        print(f"✅ Archivo encontrado: {info['path']}")
        print(f"   Tamaño: {info['size_mb']} MB")
        
        # 2. EXTRACT - Extraer datos
        print("\n📥 EXTRAYENDO DATOS...")
        extractor = TekkenEvoExtractor(
            csv_path=src.csv_path, 
            columns=Config.DEFAULT_COLUMNS
        )
        
        # Mostrar información básica del dataset
        basic_info = extractor.get_basic_info()
        print(f"   Columnas encontradas: {basic_info['total_columns']}")
        print(f"   Nombres de columnas: {basic_info['column_names'][:5]}...")  # Solo primeras 5
        
        # Extraer datos completos
        df_raw = extractor.extract()
        print(f"✅ Datos extraídos: {len(df_raw)} registros, {len(df_raw.columns)} columnas")
        
        # 3. TRANSFORM - Limpiar y transformar datos
        print("\n🔄 TRANSFORMANDO Y LIMPIANDO DATOS...")
        transformer = TekkenEvoTransformer(
            valid_series=Config.VALID_SERIES,
            valid_games=Config.VALID_GAMES
        )
        
        df_clean = transformer.clean(df_raw)
        print(f"✅ Datos transformados: {len(df_clean)} registros (eliminados: {len(df_raw) - len(df_clean)})")
        
        # Generar estadísticas
        stats = transformer.get_summary_stats(df_clean)
        print("\n📊 ESTADÍSTICAS DEL DATASET LIMPIO:")
        if 'years_covered' in stats:
            years = stats['years_covered']
            print(f"   📅 Años cubiertos: {years['min']} - {years['max']} ({years['unique_count']} años únicos)")
        
        if 'games' in stats:
            print("   🎮 Juegos más frecuentes:")
            for game, count in list(stats['games'].items())[:5]:
                print(f"      {game}: {count} partidos")
        
        if 'countries' in stats:
            print("   🌍 Países más frecuentes:")
            for country, count in list(stats['countries'].items())[:5]:
                print(f"      {country}: {count} apariciones")
        
        # 4. LOAD - Cargar datos procesados
        print("\n💾 GUARDANDO DATOS PROCESADOS...")
        loader = TekkenEvoLoader(out_path=Config.OUTPUT_FILE)
        
        # Validar antes de guardar
        validation = loader.validate_before_save(df_clean)
        
        if not validation['is_valid']:
            print("❌ ERRORES DE VALIDACIÓN:")
            for error in validation['errors']:
                print(f"   • {error}")
            sys.exit(1)
        
        if validation['warnings']:
            print("⚠️  ADVERTENCIAS:")
            for warning in validation['warnings']:
                print(f"   • {warning}")
        
        # Guardar en múltiples formatos
        saved_files = loader.save_complete_dataset(
            df=df_clean,
            stats=stats,
            save_formats=['csv', 'parquet', 'json', 'report']
        )
        
        print("\n🎉 ¡ETL COMPLETADO EXITOSAMENTE!")
        print("📁 Archivos generados:")
        for format_type, file_path in saved_files.items():
            print(f"   {format_type.upper()}: {file_path}")
        
        # Mostrar resumen final
        print(f"\n📈 RESUMEN FINAL:")
        print(f"   • Registros originales: {len(df_raw)}")
        print(f"   • Registros finales: {len(df_clean)}")
        print(f"   • Tasa de retención: {(len(df_clean)/len(df_raw)*100):.1f}%")
        print(f"   • Archivo principal: {Config.OUTPUT_FILE}")
        
    except FileNotFoundError as e:
        print(f"❌ ERROR: Archivo no encontrado - {e}")
        sys.exit(1)
    except Exception as e:
        print(f"❌ ERROR INESPERADO: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

def run_quick_analysis():
    """
    Función para hacer un análisis rápido sin procesar todos los datos.
    """
    print("🔍 ANÁLISIS RÁPIDO DEL DATASET")
    print("=" * 35)
    
    try:
        src = TekkenEvoSource.default()
        if not src.exists():
            print(f"❌ Archivo no encontrado: {src.csv_path}")
            return
        
        extractor = TekkenEvoExtractor(
            csv_path=src.csv_path, 
            columns=Config.DEFAULT_COLUMNS
        )
        
        info = extractor.get_basic_info()
        print(f"📊 Información del dataset:")
        print(f"   • Total de columnas: {info['total_columns']}")
        print(f"   • Columnas: {', '.join(info['column_names'])}")
        print(f"   • Muestra de datos:")
        
        for i, record in enumerate(info['sample_data'][:3], 1):
            print(f"     Registro {i}: {list(record.values())[:4]}...")  # Solo primeros 4 campos
            
    except Exception as e:
        print(f"❌ Error en análisis rápido: {e}")

if __name__ == "__main__":
    # Verificar si se pasó argumento para análisis rápido
    if len(sys.argv) > 1 and sys.argv[1] == "--quick":
        run_quick_analysis()
    else:
        main()