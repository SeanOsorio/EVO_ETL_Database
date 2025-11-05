# visualizations/interactive_plots.py
"""
Script interactivo para visualizar las gráficas de Tekken EVO.

Este script permite ver las gráficas una por una de forma interactiva.
"""

import sys
from pathlib import Path

# Agregar el directorio padre al path para importar módulos
sys.path.append(str(Path(__file__).parent.parent))

from visualizations.tekken_evo_plots import TekkenEvoVisualizer
from config.config import Config

def main():
    """
    Script interactivo para mostrar las visualizaciones.
    """
    print("🎮 VISUALIZACIONES INTERACTIVAS - TEKKEN EVO")
    print("=" * 45)
    
    try:
        # Verificar datos
        data_path = Config.OUTPUT_FILE
        if not data_path.exists():
            print(f"❌ Error: No se encontró el archivo de datos: {data_path}")
            print("   Ejecuta primero: python main.py")
            return
        
        # Crear visualizador
        visualizer = TekkenEvoVisualizer(data_path=data_path)
        
        # Mostrar estadísticas
        stats = visualizer.get_summary_stats()
        print(f"📊 Dataset: {stats['total_matches']} partidos, {stats['unique_countries']} países")
        print(f"🎯 Años: {stats['year_range'][0]}-{stats['year_range'][1]}")
        
        while True:
            print(f"\n🎨 OPCIONES DE VISUALIZACIÓN:")
            print("1. 🌍 Distribución de países participantes")
            print("2. 📈 Evolución de juegos por año")
            print("3. ⚔️  Análisis de personajes más utilizados")
            print("4. 🎯 Generar todas las gráficas")
            print("5. 📊 Ver estadísticas detalladas")
            print("0. ❌ Salir")
            
            choice = input("\n🔢 Selecciona una opción (0-5): ").strip()
            
            if choice == "1":
                print("\n🌍 Mostrando distribución por países...")
                visualizer.plot_country_distribution(save=False, show=True)
                
            elif choice == "2":
                print("\n📈 Mostrando evolución de juegos...")
                visualizer.plot_games_evolution(save=False, show=True)
                
            elif choice == "3":
                print("\n⚔️ Mostrando análisis de personajes...")
                visualizer.plot_character_usage(save=False, show=True)
                
            elif choice == "4":
                print("\n🎯 Generando todas las gráficas...")
                output_dir = Path("visualizations/plots")
                visualizer.output_dir = output_dir
                visualizer.generate_all_plots(save=True, show=False)
                print(f"✅ Gráficas guardadas en: {output_dir}")
                
            elif choice == "5":
                print("\n📊 ESTADÍSTICAS DETALLADAS:")
                print(f"   • Total de partidos: {stats['total_matches']}")
                print(f"   • Países únicos: {stats['unique_countries']}")
                print(f"   • Juegos únicos: {stats['unique_games']}")
                print(f"   • Rango de años: {stats['year_range'][0]} - {stats['year_range'][1]}")
                print(f"   • Juego más común: {stats['most_common_game']}")
                print(f"   • País más común: {stats['most_common_country']}")
                
                # Estadísticas adicionales
                df = visualizer.df
                print(f"\n🔍 ESTADÍSTICAS ADICIONALES:")
                print(f"   • Partidos por año (promedio): {stats['total_matches'] / (stats['year_range'][1] - stats['year_range'][0] + 1):.1f}")
                print(f"   • Años con más actividad: {df.groupby('year').size().idxmax()}")
                print(f"   • Series más común: {df['series'].value_counts().index[0]}")
                
            elif choice == "0":
                print("\n👋 ¡Hasta luego!")
                break
                
            else:
                print("\n❌ Opción no válida. Por favor, selecciona 0-5.")
            
            input("\n⏸️  Presiona Enter para continuar...")
    
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()