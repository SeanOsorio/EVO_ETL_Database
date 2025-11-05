# visualizations/generate_plots.py
"""
Script principal para generar todas las visualizaciones de Tekken EVO.

Uso:
    python visualizations/generate_plots.py
"""

import sys
from pathlib import Path

# Agregar el directorio padre al path para importar módulos
sys.path.append(str(Path(__file__).parent.parent))

from visualizations.tekken_evo_plots import TekkenEvoVisualizer
from config.config import Config

def main():
    """
    Función principal para generar todas las visualizaciones.
    """
    print("🎨 GENERADOR DE VISUALIZACIONES - TEKKEN EVO")
    print("=" * 50)
    
    try:
        # Verificar que existe el archivo de datos limpios
        data_path = Config.OUTPUT_FILE
        if not data_path.exists():
            print(f"❌ Error: No se encontró el archivo de datos limpios: {data_path}")
            print("   Ejecuta primero: python main.py")
            return
        
        # Crear visualizador
        output_dir = Path("visualizations/plots")
        visualizer = TekkenEvoVisualizer(data_path=data_path, output_dir=output_dir)
        
        # Mostrar estadísticas resumen
        stats = visualizer.get_summary_stats()
        print(f"\n📊 ESTADÍSTICAS DEL DATASET:")
        print(f"   • Total de partidos: {stats['total_matches']}")
        print(f"   • Países únicos: {stats['unique_countries']}")
        print(f"   • Juegos únicos: {stats['unique_games']}")
        print(f"   • Rango de años: {stats['year_range'][0]} - {stats['year_range'][1]}")
        print(f"   • Juego más común: {stats['most_common_game']}")
        print(f"   • País más común: {stats['most_common_country']}")
        
        # Generar todas las gráficas
        print(f"\n🎯 Generando visualizaciones...")
        figures = visualizer.generate_all_plots(save=True, show=False)
        
        # Mostrar resumen final
        print(f"\n🎉 ¡VISUALIZACIONES COMPLETADAS!")
        print(f"📁 Ubicación: {output_dir.absolute()}")
        print(f"📈 Gráficas generadas:")
        for name, fig in figures.items():
            print(f"   ✅ {name}.png")
        
        print(f"\n💡 Para ver las gráficas, navega a la carpeta 'visualizations/plots/'")
        
    except Exception as e:
        print(f"❌ Error al generar visualizaciones: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()