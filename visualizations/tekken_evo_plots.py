# visualizations/tekken_evo_plots.py
"""
Módulo de visualizaciones para el dataset de Tekken EVO usando Seaborn.

Este módulo genera tres tipos de gráficas principales:
1. Distribución de países participantes
2. Evolución de juegos de Tekken por año 
3. Análisis de personajes más utilizados
"""

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from pathlib import Path
from typing import Optional, Tuple, Dict, Any
import warnings

# Configurar warnings
warnings.filterwarnings('ignore')

# Configurar estilo de Seaborn
sns.set_theme(style="whitegrid", palette="husl")
plt.rcParams.update({
    'figure.figsize': (12, 8),
    'font.size': 11,
    'axes.titlesize': 16,
    'axes.labelsize': 12,
    'xtick.labelsize': 10,
    'ytick.labelsize': 10,
    'legend.fontsize': 10
})

class TekkenEvoVisualizer:
    """
    Clase para generar visualizaciones del dataset de Tekken EVO.
    """
    
    def __init__(self, data_path: Path, output_dir: Optional[Path] = None):
        """
        Inicializa el visualizador.
        
        Args:
            data_path: Ruta al archivo CSV limpio
            output_dir: Directorio donde guardar las gráficas
        """
        self.data_path = Path(data_path)
        self.output_dir = output_dir or self.data_path.parent / "plots"
        self.output_dir.mkdir(exist_ok=True)
        
        # Cargar datos
        self.df = self._load_data()
        
        # Configurar paletas de colores
        self.color_palettes = {
            'countries': 'Set3',
            'games': 'viridis',
            'characters': 'tab20',
            'years': 'coolwarm'
        }
    
    def _load_data(self) -> pd.DataFrame:
        """Carga y prepara los datos para visualización."""
        try:
            df = pd.read_csv(self.data_path)
            print(f"✅ Datos cargados: {len(df)} registros")
            return df
        except Exception as e:
            raise FileNotFoundError(f"Error al cargar datos: {e}")
    
    def plot_country_distribution(self, save: bool = True, show: bool = True) -> plt.Figure:
        """
        Gráfica 1: Distribución de países participantes en torneos EVO.
        
        Muestra un gráfico de barras con los países que más han participado
        en torneos de Tekken EVO, combinando P1 y P2.
        """
        print("🌍 Generando gráfica de distribución por países...")
        
        # Combinar países de P1 y P2
        all_countries = pd.concat([
            self.df['p1_country'], 
            self.df['p2_country']
        ]).dropna()
        
        # Contar frecuencias
        country_counts = all_countries.value_counts().head(15)
        
        # Crear la figura
        fig, ax = plt.subplots(figsize=(14, 8))
        
        # Crear el gráfico de barras
        bars = sns.barplot(
            x=country_counts.values,
            y=country_counts.index,
            palette=self.color_palettes['countries'],
            ax=ax
        )
        
        # Personalizar el gráfico
        ax.set_title('🌍 Top 15 Países en Torneos de Tekken EVO (2005-2024)', 
                    fontsize=18, fontweight='bold', pad=20)
        ax.set_xlabel('Número de Participaciones', fontsize=14, fontweight='bold')
        ax.set_ylabel('País', fontsize=14, fontweight='bold')
        
        # Agregar valores en las barras
        for i, bar in enumerate(bars.patches):
            width = bar.get_width()
            ax.text(width + 1, bar.get_y() + bar.get_height()/2, 
                   f'{int(width)}', 
                   ha='left', va='center', fontweight='bold', fontsize=10)
        
        # Agregar información adicional
        total_matches = len(self.df)
        unique_countries = len(all_countries.unique())
        
        info_text = f"Total de partidos: {total_matches}\nPaíses únicos: {unique_countries}"
        ax.text(0.02, 0.98, info_text, transform=ax.transAxes, 
               bbox=dict(boxstyle='round', facecolor='lightblue', alpha=0.7),
               verticalalignment='top', fontsize=10)
        
        # Mejorar diseño
        plt.tight_layout()
        
        # Guardar gráfica
        if save:
            output_path = self.output_dir / "country_distribution.png"
            fig.savefig(output_path, dpi=300, bbox_inches='tight')
            print(f"✅ Gráfica guardada: {output_path}")
        
        if show:
            plt.show()
        
        return fig
    
    def plot_games_evolution(self, save: bool = True, show: bool = True) -> plt.Figure:
        """
        Gráfica 2: Evolución de juegos de Tekken por año.
        
        Muestra un gráfico de líneas apiladas que ilustra cómo han evolucionado
        los diferentes juegos de Tekken en los torneos EVO a lo largo del tiempo.
        """
        print("📈 Generando gráfica de evolución de juegos por año...")
        
        # Preparar datos
        games_by_year = self.df.groupby(['year', 'game']).size().reset_index(name='matches')
        games_pivot = games_by_year.pivot(index='year', columns='game', values='matches').fillna(0)
        
        # Crear la figura
        fig, ax = plt.subplots(figsize=(15, 8))
        
        # Crear gráfico de área apilada
        games_pivot.plot(kind='area', stacked=True, alpha=0.7, ax=ax, 
                        colormap=self.color_palettes['games'])
        
        # Personalizar el gráfico
        ax.set_title('🎮 Evolución de Juegos de Tekken en EVO (2005-2024)', 
                    fontsize=18, fontweight='bold', pad=20)
        ax.set_xlabel('Año', fontsize=14, fontweight='bold')
        ax.set_ylabel('Número de Partidos', fontsize=14, fontweight='bold')
        
        # Personalizar leyenda
        ax.legend(title='Juegos de Tekken', 
                 bbox_to_anchor=(1.05, 1), 
                 loc='upper left',
                 fontsize=10,
                 title_fontsize=12)
        
        # Agregar línea de tendencia total
        total_by_year = games_pivot.sum(axis=1)
        ax2 = ax.twinx()
        ax2.plot(total_by_year.index, total_by_year.values, 
                color='red', linewidth=3, marker='o', 
                label='Total de Partidos', alpha=0.8)
        ax2.set_ylabel('Total de Partidos por Año', fontsize=12, color='red')
        ax2.legend(loc='upper right')
        
        # Agregar información de picos
        peak_year = total_by_year.idxmax()
        peak_value = total_by_year.max()
        
        ax.annotate(f'Pico: {peak_year}\n({peak_value} partidos)', 
                   xy=(peak_year, peak_value), 
                   xytext=(peak_year + 2, peak_value + 5),
                   arrowprops=dict(arrowstyle='->', color='red', lw=2),
                   fontsize=10, fontweight='bold',
                   bbox=dict(boxstyle='round', facecolor='yellow', alpha=0.7))
        
        # Mejorar diseño
        plt.tight_layout()
        
        # Guardar gráfica
        if save:
            output_path = self.output_dir / "games_evolution.png"
            fig.savefig(output_path, dpi=300, bbox_inches='tight')
            print(f"✅ Gráfica guardada: {output_path}")
        
        if show:
            plt.show()
        
        return fig
    
    def plot_character_usage(self, save: bool = True, show: bool = True) -> plt.Figure:
        """
        Gráfica 3: Análisis de personajes más utilizados.
        
        Muestra un gráfico de barras horizontales con los personajes más populares
        en los torneos EVO, incluyendo análisis de win rate.
        """
        print("⚔️ Generando gráfica de uso de personajes...")
        
        # Combinar personajes de P1 y P2, manejando múltiples personajes
        all_characters = []
        
        for _, row in self.df.iterrows():
            # Procesar personajes de P1
            if pd.notna(row['p1_char']):
                chars = [char.strip() for char in str(row['p1_char']).split('/')]
                for char in chars:
                    all_characters.append({
                        'character': char,
                        'player': 'p1',
                        'winner': row['winner'] == row['p1']
                    })
            
            # Procesar personajes de P2  
            if pd.notna(row['p2_char']):
                chars = [char.strip() for char in str(row['p2_char']).split('/')]
                for char in chars:
                    all_characters.append({
                        'character': char,
                        'player': 'p2',
                        'winner': row['winner'] == row['p2']
                    })
        
        # Crear DataFrame de personajes
        char_df = pd.DataFrame(all_characters)
        
        # Calcular estadísticas
        char_stats = char_df.groupby('character').agg({
            'winner': ['count', 'sum']
        }).round(2)
        
        char_stats.columns = ['total_usage', 'wins']
        char_stats['win_rate'] = (char_stats['wins'] / char_stats['total_usage'] * 100).round(1)
        
        # Filtrar personajes con al menos 5 usos
        char_stats = char_stats[char_stats['total_usage'] >= 5]
        char_stats = char_stats.sort_values('total_usage', ascending=True).tail(20)
        
        # Crear la figura con subplots
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(20, 10))
        
        # Gráfica 1: Uso total de personajes
        bars1 = sns.barplot(
            x=char_stats['total_usage'],
            y=char_stats.index,
            palette=self.color_palettes['characters'],
            ax=ax1
        )
        
        ax1.set_title('⚔️ Top 20 Personajes Más Utilizados', 
                     fontsize=16, fontweight='bold', pad=15)
        ax1.set_xlabel('Número de Usos', fontsize=12, fontweight='bold')
        ax1.set_ylabel('Personaje', fontsize=12, fontweight='bold')
        
        # Agregar valores en las barras
        for bar in bars1.patches:
            width = bar.get_width()
            ax1.text(width + 0.5, bar.get_y() + bar.get_height()/2, 
                    f'{int(width)}', 
                    ha='left', va='center', fontweight='bold', fontsize=9)
        
        # Gráfica 2: Win rate de personajes (solo los más usados)
        top_chars = char_stats.tail(15)  # Top 15 más usados
        
        # Crear colores basados en win rate
        colors = plt.cm.RdYlGn(top_chars['win_rate'] / 100)  # Normalizar win rate
        
        bars2 = ax2.barh(range(len(top_chars)), top_chars['win_rate'], color=colors)
        ax2.set_yticks(range(len(top_chars)))
        ax2.set_yticklabels(top_chars.index)
        
        ax2.set_title('🏆 Win Rate de Top 15 Personajes', 
                     fontsize=16, fontweight='bold', pad=15)
        ax2.set_xlabel('Win Rate (%)', fontsize=12, fontweight='bold')
        ax2.set_ylabel('Personaje', fontsize=12, fontweight='bold')
        
        # Agregar valores de win rate
        for i, (bar, rate) in enumerate(zip(bars2, top_chars['win_rate'])):
            ax2.text(rate + 1, bar.get_y() + bar.get_height()/2, 
                    f'{rate}%', 
                    ha='left', va='center', fontweight='bold', fontsize=9)
        
        # Agregar línea de referencia en 50%
        ax2.axvline(x=50, color='gray', linestyle='--', alpha=0.7, linewidth=2)
        ax2.text(52, len(top_chars)/2, 'Win Rate\nPromedio', 
                rotation=90, va='center', fontsize=10, alpha=0.7)
        
        # Agregar información general
        total_chars = len(char_df['character'].unique())
        most_used = char_stats['total_usage'].idxmax()
        most_used_count = char_stats['total_usage'].max()
        
        info_text = f"Total de personajes únicos: {total_chars}\nMás usado: {most_used} ({most_used_count} veces)"
        ax1.text(0.02, 0.98, info_text, transform=ax1.transAxes, 
                bbox=dict(boxstyle='round', facecolor='lightgreen', alpha=0.7),
                verticalalignment='top', fontsize=10)
        
        # Mejorar diseño
        plt.tight_layout()
        
        # Guardar gráfica
        if save:
            output_path = self.output_dir / "character_usage.png"
            fig.savefig(output_path, dpi=300, bbox_inches='tight')
            print(f"✅ Gráfica guardada: {output_path}")
        
        if show:
            plt.show()
        
        return fig
    
    def generate_all_plots(self, save: bool = True, show: bool = False) -> Dict[str, plt.Figure]:
        """
        Genera todas las gráficas de una vez.
        
        Returns:
            Dict con las tres figuras generadas
        """
        print("🎨 Generando todas las visualizaciones...")
        
        figures = {}
        
        try:
            figures['countries'] = self.plot_country_distribution(save=save, show=show)
            figures['games'] = self.plot_games_evolution(save=save, show=show)
            figures['characters'] = self.plot_character_usage(save=save, show=show)
            
            print(f"\n🎉 ¡Todas las gráficas generadas exitosamente!")
            print(f"📁 Gráficas guardadas en: {self.output_dir}")
            
        except Exception as e:
            print(f"❌ Error al generar gráficas: {e}")
            raise
        
        return figures
    
    def get_summary_stats(self) -> Dict[str, Any]:
        """
        Retorna estadísticas resumen para las visualizaciones.
        """
        stats = {
            'total_matches': len(self.df),
            'unique_countries': len(pd.concat([self.df['p1_country'], self.df['p2_country']]).dropna().unique()),
            'unique_games': len(self.df['game'].unique()),
            'year_range': (self.df['year'].min(), self.df['year'].max()),
            'most_common_game': self.df['game'].value_counts().index[0],
            'most_common_country': pd.concat([self.df['p1_country'], self.df['p2_country']]).value_counts().index[0]
        }
        
        return stats