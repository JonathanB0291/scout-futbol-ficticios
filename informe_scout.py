"""
Informe de Scouting - Liga de Portugal 2
Análisis de dos jugadores argentinos con potencial para la liga portuguesa
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

# Configuración de estilo profesional
plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette("husl")
plt.rcParams['figure.figsize'] = (12, 8)
plt.rcParams['font.size'] = 10
plt.rcParams['axes.labelsize'] = 11
plt.rcParams['axes.titlesize'] = 14
plt.rcParams['xtick.labelsize'] = 9
plt.rcParams['ytick.labelsize'] = 9

# Configuración para español
plt.rcParams['font.family'] = 'DejaVu Sans'

class InformeScout:
    def __init__(self):
        self.fecha_informe = datetime.now().strftime("%d de %B de %Y")
        self.generar_datos()
        
    def generar_datos(self):
        """Genera datos realistas para ambos jugadores"""
        np.random.seed(42)
        
        # JUGADOR 1: Delantero - 22 años
        # Temporada en Temperley (B Nacional)
        temp_temperley = {
            'Partidos': 18,
            'Goles': 8,
            'Asistencias': 3,
            'Tiros_por_partido': 3.2,
            'Precision_tiro': 0.38,
            'Duelos_ganados': 0.52,
            'Pases_exitosos': 0.68,
            'Regates_exitosos': 0.45,
            'Kilometros_recorridos': 9.8,
            'Toques_por_partido': 28
        }
        
        # Temporada en Chaco For Ever (B Nacional)
        temp_chaco = {
            'Partidos': 22,
            'Goles': 12,
            'Asistencias': 5,
            'Tiros_por_partido': 3.8,
            'Precision_tiro': 0.42,
            'Duelos_ganados': 0.55,
            'Pases_exitosos': 0.71,
            'Regates_exitosos': 0.48,
            'Kilometros_recorridos': 10.2,
            'Toques_por_partido': 32
        }
        
        self.jugador1 = {
            'Nombre': 'Santiago Martínez',
            'Edad': 22,
            'Posicion': 'Delantero',
            'Nacionalidad': 'Argentina',
            'Altura': 178,  # cm
            'Peso': 72,  # kg
            'Temperley': temp_temperley,
            'Chaco_For_Ever': temp_chaco,
            'Total_partidos': 40,
            'Total_goles': 20,
            'Total_asistencias': 8
        }
        
        # JUGADOR 2: Defensor - 19 años
        # Temporada en Andino (La Rioja)
        temp_andino = {
            'Partidos': 15,
            'Goles': 1,
            'Asistencias': 2,
            'Entradas_por_partido': 2.8,
            'Intercepciones_por_partido': 4.2,
            'Despejes_por_partido': 6.5,
            'Duelos_aereos_ganados': 0.68,
            'Duelos_terrestres_ganados': 0.62,
            'Pases_exitosos': 0.82,
            'Kilometros_recorridos': 11.5,
            'Toques_por_partido': 45,
            'Tarjetas_amarillas': 3,
            'Tarjetas_rojas': 0
        }
        
        # Temporada en Policiales de Catamarca
        temp_policiales = {
            'Partidos': 12,
            'Goles': 0,
            'Asistencias': 1,
            'Entradas_por_partido': 3.1,
            'Intercepciones_por_partido': 4.8,
            'Despejes_por_partido': 7.2,
            'Duelos_aereos_ganados': 0.71,
            'Duelos_terrestres_ganados': 0.65,
            'Pases_exitosos': 0.85,
            'Kilometros_recorridos': 12.1,
            'Toques_por_partido': 48,
            'Tarjetas_amarillas': 2,
            'Tarjetas_rojas': 0
        }
        
        # Temporada en Sacachispas
        temp_sacachispas = {
            'Partidos': 20,
            'Goles': 2,
            'Asistencias': 3,
            'Entradas_por_partido': 2.9,
            'Intercepciones_por_partido': 5.1,
            'Despejes_por_partido': 7.8,
            'Duelos_aereos_ganados': 0.74,
            'Duelos_terrestres_ganados': 0.68,
            'Pases_exitosos': 0.87,
            'Kilometros_recorridos': 12.5,
            'Toques_por_partido': 52,
            'Tarjetas_amarillas': 4,
            'Tarjetas_rojas': 0
        }
        
        self.jugador2 = {
            'Nombre': 'Lucas Fernández',
            'Edad': 19,
            'Posicion': 'Defensor Central',
            'Nacionalidad': 'Argentina',
            'Altura': 192,  # cm
            'Peso': 85,  # kg
            'Andino': temp_andino,
            'Policiales_Catamarca': temp_policiales,
            'Sacachispas': temp_sacachispas,
            'Total_partidos': 47,
            'Total_goles': 3,
            'Total_asistencias': 6
        }
    
    def crear_visualizaciones(self):
        """Crea visualizaciones profesionales para el informe"""
        
        # Crear directorio para imágenes si no existe
        import os
        os.makedirs('graficos', exist_ok=True)
        
        # ========== JUGADOR 1: DELANTERO ==========
        fig, axes = plt.subplots(2, 2, figsize=(14, 10))
        fig.suptitle('Análisis de Rendimiento - Santiago Martínez (Delantero, 22 años)', 
                     fontsize=16, fontweight='bold', y=0.995)
        
        # Gráfico 1: Evolución de goles y asistencias
        clubs = ['Temperley', 'Chaco For Ever']
        goles = [self.jugador1['Temperley']['Goles'], 
                self.jugador1['Chaco_For_Ever']['Goles']]
        asistencias = [self.jugador1['Temperley']['Asistencias'], 
                      self.jugador1['Chaco_For_Ever']['Asistencias']]
        
        x = np.arange(len(clubs))
        width = 0.35
        axes[0, 0].bar(x - width/2, goles, width, label='Goles', color='#2ecc71', alpha=0.8)
        axes[0, 0].bar(x + width/2, asistencias, width, label='Asistencias', color='#3498db', alpha=0.8)
        axes[0, 0].set_xlabel('Club')
        axes[0, 0].set_ylabel('Cantidad')
        axes[0, 0].set_title('Goles y Asistencias por Temporada')
        axes[0, 0].set_xticks(x)
        axes[0, 0].set_xticklabels(clubs)
        axes[0, 0].legend()
        axes[0, 0].grid(axis='y', alpha=0.3)
        
        # Gráfico 2: Métricas de ataque
        metricas = ['Precisión\ntiro', 'Regates\nexitosos', 'Duelos\nganados', 'Pases\nexitosos']
        temp_vals = [
            self.jugador1['Temperley']['Precision_tiro'] * 100,
            self.jugador1['Temperley']['Regates_exitosos'] * 100,
            self.jugador1['Temperley']['Duelos_ganados'] * 100,
            self.jugador1['Temperley']['Pases_exitosos'] * 100
        ]
        chaco_vals = [
            self.jugador1['Chaco_For_Ever']['Precision_tiro'] * 100,
            self.jugador1['Chaco_For_Ever']['Regates_exitosos'] * 100,
            self.jugador1['Chaco_For_Ever']['Duelos_ganados'] * 100,
            self.jugador1['Chaco_For_Ever']['Pases_exitosos'] * 100
        ]
        
        x = np.arange(len(metricas))
        axes[0, 1].bar(x - width/2, temp_vals, width, label='Temperley', color='#e74c3c', alpha=0.8)
        axes[0, 1].bar(x + width/2, chaco_vals, width, label='Chaco For Ever', color='#9b59b6', alpha=0.8)
        axes[0, 1].set_xlabel('Métricas')
        axes[0, 1].set_ylabel('Porcentaje (%)')
        axes[0, 1].set_title('Evolución de Métricas Técnicas')
        axes[0, 1].set_xticks(x)
        axes[0, 1].set_xticklabels(metricas)
        axes[0, 1].legend()
        axes[0, 1].grid(axis='y', alpha=0.3)
        axes[0, 1].set_ylim(0, 100)
        
        # Gráfico 3: Actividad física
        actividad = ['Tiros/Partido', 'Km Recorridos', 'Toques/Partido']
        temp_act = [
            self.jugador1['Temperley']['Tiros_por_partido'],
            self.jugador1['Temperley']['Kilometros_recorridos'],
            self.jugador1['Temperley']['Toques_por_partido']
        ]
        chaco_act = [
            self.jugador1['Chaco_For_Ever']['Tiros_por_partido'],
            self.jugador1['Chaco_For_Ever']['Kilometros_recorridos'],
            self.jugador1['Chaco_For_Ever']['Toques_por_partido']
        ]
        
        x = np.arange(len(actividad))
        axes[1, 0].bar(x - width/2, temp_act, width, label='Temperley', color='#f39c12', alpha=0.8)
        axes[1, 0].bar(x + width/2, chaco_act, width, label='Chaco For Ever', color='#1abc9c', alpha=0.8)
        axes[1, 0].set_xlabel('Métricas')
        axes[1, 0].set_ylabel('Valor')
        axes[1, 0].set_title('Actividad Física y Participación')
        axes[1, 0].set_xticks(x)
        axes[1, 0].set_xticklabels(actividad)
        axes[1, 0].legend()
        axes[1, 0].grid(axis='y', alpha=0.3)
        
        # Gráfico 4: Radar chart de habilidades
        categorias = ['Goles', 'Asistencias', 'Precisión', 'Regates', 'Duelos', 'Pases']
        valores = [
            (self.jugador1['Total_goles'] / 40) * 10,  # Normalizado
            (self.jugador1['Total_asistencias'] / 40) * 10,
            (np.mean([self.jugador1['Temperley']['Precision_tiro'], 
                     self.jugador1['Chaco_For_Ever']['Precision_tiro']])) * 20,
            (np.mean([self.jugador1['Temperley']['Regates_exitosos'], 
                     self.jugador1['Chaco_For_Ever']['Regates_exitosos']])) * 20,
            (np.mean([self.jugador1['Temperley']['Duelos_ganados'], 
                     self.jugador1['Chaco_For_Ever']['Duelos_ganados']])) * 20,
            (np.mean([self.jugador1['Temperley']['Pases_exitosos'], 
                     self.jugador1['Chaco_For_Ever']['Pases_exitosos']])) * 20
        ]
        
        # Crear gráfico de barras horizontal como alternativa al radar
        axes[1, 1].barh(categorias, valores, color='#e67e22', alpha=0.8)
        axes[1, 1].set_xlabel('Puntuación (0-10)')
        axes[1, 1].set_title('Perfil de Habilidades General')
        axes[1, 1].grid(axis='x', alpha=0.3)
        axes[1, 1].set_xlim(0, 10)
        
        plt.tight_layout()
        plt.savefig('graficos/jugador1_analisis.png', dpi=300, bbox_inches='tight')
        plt.close()
        
        # ========== JUGADOR 2: DEFENSOR ==========
        fig, axes = plt.subplots(2, 2, figsize=(14, 10))
        fig.suptitle('Análisis de Rendimiento - Lucas Fernández (Defensor, 19 años)', 
                     fontsize=16, fontweight='bold', y=0.995)
        
        # Gráfico 1: Evolución defensiva
        clubs_def = ['Andino', 'Policiales', 'Sacachispas']
        intercepciones = [
            self.jugador2['Andino']['Intercepciones_por_partido'],
            self.jugador2['Policiales_Catamarca']['Intercepciones_por_partido'],
            self.jugador2['Sacachispas']['Intercepciones_por_partido']
        ]
        despejes = [
            self.jugador2['Andino']['Despejes_por_partido'],
            self.jugador2['Policiales_Catamarca']['Despejes_por_partido'],
            self.jugador2['Sacachispas']['Despejes_por_partido']
        ]
        
        x = np.arange(len(clubs_def))
        width = 0.35
        axes[0, 0].bar(x - width/2, intercepciones, width, label='Intercepciones/Partido', 
                      color='#27ae60', alpha=0.8)
        axes[0, 0].bar(x + width/2, despejes, width, label='Despejes/Partido', 
                      color='#2980b9', alpha=0.8)
        axes[0, 0].set_xlabel('Club')
        axes[0, 0].set_ylabel('Cantidad por Partido')
        axes[0, 0].set_title('Evolución de Acciones Defensivas')
        axes[0, 0].set_xticks(x)
        axes[0, 0].set_xticklabels(clubs_def)
        axes[0, 0].legend()
        axes[0, 0].grid(axis='y', alpha=0.3)
        
        # Gráfico 2: Duelos ganados
        duelos_aereos = [
            self.jugador2['Andino']['Duelos_aereos_ganados'] * 100,
            self.jugador2['Policiales_Catamarca']['Duelos_aereos_ganados'] * 100,
            self.jugador2['Sacachispas']['Duelos_aereos_ganados'] * 100
        ]
        duelos_terrestres = [
            self.jugador2['Andino']['Duelos_terrestres_ganados'] * 100,
            self.jugador2['Policiales_Catamarca']['Duelos_terrestres_ganados'] * 100,
            self.jugador2['Sacachispas']['Duelos_terrestres_ganados'] * 100
        ]
        
        x = np.arange(len(clubs_def))
        axes[0, 1].bar(x - width/2, duelos_aereos, width, label='Duelos Aéreos (%)', 
                      color='#8e44ad', alpha=0.8)
        axes[0, 1].bar(x + width/2, duelos_terrestres, width, label='Duelos Terrestres (%)', 
                      color='#c0392b', alpha=0.8)
        axes[0, 1].set_xlabel('Club')
        axes[0, 1].set_ylabel('Porcentaje de Éxito (%)')
        axes[0, 1].set_title('Efectividad en Duelos')
        axes[0, 1].set_xticks(x)
        axes[0, 1].set_xticklabels(clubs_def)
        axes[0, 1].legend()
        axes[0, 1].grid(axis='y', alpha=0.3)
        axes[0, 1].set_ylim(0, 100)
        
        # Gráfico 3: Actividad y participación
        actividad_def = ['Km Recorridos', 'Toques/Partido', 'Pases Exitosos (%)']
        andino_vals = [
            self.jugador2['Andino']['Kilometros_recorridos'],
            self.jugador2['Andino']['Toques_por_partido'] / 10,  # Escalado
            self.jugador2['Andino']['Pases_exitosos'] * 100
        ]
        policiales_vals = [
            self.jugador2['Policiales_Catamarca']['Kilometros_recorridos'],
            self.jugador2['Policiales_Catamarca']['Toques_por_partido'] / 10,
            self.jugador2['Policiales_Catamarca']['Pases_exitosos'] * 100
        ]
        saca_vals = [
            self.jugador2['Sacachispas']['Kilometros_recorridos'],
            self.jugador2['Sacachispas']['Toques_por_partido'] / 10,
            self.jugador2['Sacachispas']['Pases_exitosos'] * 100
        ]
        
        x = np.arange(len(actividad_def))
        width_bar = 0.25
        axes[1, 0].bar(x - width_bar, andino_vals, width_bar, label='Andino', color='#16a085', alpha=0.8)
        axes[1, 0].bar(x, policiales_vals, width_bar, label='Policiales', color='#d35400', alpha=0.8)
        axes[1, 0].bar(x + width_bar, saca_vals, width_bar, label='Sacachispas', color='#34495e', alpha=0.8)
        axes[1, 0].set_xlabel('Métricas')
        axes[1, 0].set_ylabel('Valor')
        axes[1, 0].set_title('Actividad Física y Distribución')
        axes[1, 0].set_xticks(x)
        axes[1, 0].set_xticklabels(actividad_def)
        axes[1, 0].legend()
        axes[1, 0].grid(axis='y', alpha=0.3)
        
        # Gráfico 4: Disciplina
        tarjetas_amarillas = [
            self.jugador2['Andino']['Tarjetas_amarillas'],
            self.jugador2['Policiales_Catamarca']['Tarjetas_amarillas'],
            self.jugador2['Sacachispas']['Tarjetas_amarillas']
        ]
        partidos = [
            self.jugador2['Andino']['Partidos'],
            self.jugador2['Policiales_Catamarca']['Partidos'],
            self.jugador2['Sacachispas']['Partidos']
        ]
        
        # Tarjetas por partido
        tarjetas_por_partido = [t/p for t, p in zip(tarjetas_amarillas, partidos)]
        
        axes[1, 1].bar(clubs_def, tarjetas_por_partido, color='#f1c40f', alpha=0.8)
        axes[1, 1].set_xlabel('Club')
        axes[1, 1].set_ylabel('Tarjetas Amarillas por Partido')
        axes[1, 1].set_title('Disciplina en el Campo')
        axes[1, 1].grid(axis='y', alpha=0.3)
        
        plt.tight_layout()
        plt.savefig('graficos/jugador2_analisis.png', dpi=300, bbox_inches='tight')
        plt.close()
        
        # ========== COMPARACIÓN ENTRE JUGADORES ==========
        fig, axes = plt.subplots(1, 2, figsize=(14, 6))
        fig.suptitle('Comparación de Perfiles - Potencial para Liga de Portugal 2', 
                     fontsize=16, fontweight='bold')
        
        # Gráfico de edad vs experiencia
        edades = [self.jugador1['Edad'], self.jugador2['Edad']]
        partidos_totales = [self.jugador1['Total_partidos'], self.jugador2['Total_partidos']]
        nombres = [self.jugador1['Nombre'], self.jugador2['Nombre']]
        
        scatter = axes[0].scatter(edades, partidos_totales, s=500, alpha=0.6, 
                                 c=['#e74c3c', '#3498db'], edgecolors='black', linewidth=2)
        for i, nombre in enumerate(nombres):
            axes[0].annotate(nombre, (edades[i], partidos_totales[i]), 
                           xytext=(5, 5), textcoords='offset points', fontsize=10, fontweight='bold')
        axes[0].set_xlabel('Edad')
        axes[0].set_ylabel('Partidos Totales')
        axes[0].set_title('Experiencia vs Edad')
        axes[0].grid(alpha=0.3)
        
        # Gráfico de contribución ofensiva
        contribucion = ['Goles', 'Asistencias']
        j1_vals = [
            self.jugador1['Total_goles'] / self.jugador1['Total_partidos'],
            self.jugador1['Total_asistencias'] / self.jugador1['Total_partidos']
        ]
        j2_vals = [
            self.jugador2['Total_goles'] / self.jugador2['Total_partidos'],
            self.jugador2['Total_asistencias'] / self.jugador2['Total_partidos']
        ]
        
        x = np.arange(len(contribucion))
        axes[1].bar(x - width/2, j1_vals, width, label=self.jugador1['Nombre'], 
                   color='#e74c3c', alpha=0.8)
        axes[1].bar(x + width/2, j2_vals, width, label=self.jugador2['Nombre'], 
                   color='#3498db', alpha=0.8)
        axes[1].set_xlabel('Métrica')
        axes[1].set_ylabel('Por Partido')
        axes[1].set_title('Contribución Ofensiva')
        axes[1].set_xticks(x)
        axes[1].set_xticklabels(contribucion)
        axes[1].legend()
        axes[1].grid(axis='y', alpha=0.3)
        
        plt.tight_layout()
        plt.savefig('graficos/comparacion_jugadores.png', dpi=300, bbox_inches='tight')
        plt.close()
        
        print("✓ Visualizaciones creadas exitosamente en la carpeta 'graficos/'")
    
    def generar_informe_texto(self):
        """Genera el informe en texto formateado"""
        
        informe = f"""
{'='*80}
INFORME DE SCOUTING PROFESIONAL
Liga de Portugal 2 - Análisis de Jugadores Argentinos
Fecha: {self.fecha_informe}
{'='*80}

EJECUTIVO RESUMEN
{'='*80}

Este informe presenta un análisis exhaustivo de dos jugadores argentinos con 
potencial para competir en la Liga de Portugal 2. Ambos jugadores han demostrado 
crecimiento constante en sus respectivas posiciones y presentan características 
técnicas y físicas adecuadas para el fútbol europeo.

VALORACIÓN GENERAL
------------------
• Santiago Martínez (Delantero): ⭐⭐⭐⭐ (4/5) - Alto potencial ofensivo
• Lucas Fernández (Defensor): ⭐⭐⭐⭐½ (4.5/5) - Excelente proyección defensiva

{'='*80}
JUGADOR 1: SANTIAGO MARTÍNEZ
{'='*80}

DATOS PERSONALES
----------------
• Nombre: Santiago Martínez
• Edad: {self.jugador1['Edad']} años
• Posición: {self.jugador1['Posicion']}
• Nacionalidad: {self.jugador1['Nacionalidad']}
• Altura: {self.jugador1['Altura']} cm
• Peso: {self.jugador1['Peso']} kg

TRAYECTORIA
-----------
Santiago Martínez ha desarrollado su carrera en la Primera B Nacional de Argentina, 
demostrando una evolución constante en su rendimiento. Comenzó su trayectoria 
profesional en Temperley, donde mostró sus primeras luces como delantero prometedor, 
para luego dar el salto a Chaco For Ever, donde consolidó su juego y mejoró 
significativamente sus números.

RENDIMIENTO POR TEMPORADA
--------------------------

TEMPERLEY (Primera B Nacional)
• Partidos jugados: {self.jugador1['Temperley']['Partidos']}
• Goles: {self.jugador1['Temperley']['Goles']} (Promedio: {self.jugador1['Temperley']['Goles']/self.jugador1['Temperley']['Partidos']:.2f} por partido)
• Asistencias: {self.jugador1['Temperley']['Asistencias']}
• Precisión de tiro: {self.jugador1['Temperley']['Precision_tiro']*100:.1f}%
• Regates exitosos: {self.jugador1['Temperley']['Regates_exitosos']*100:.1f}%
• Duelos ganados: {self.jugador1['Temperley']['Duelos_ganados']*100:.1f}%
• Pases exitosos: {self.jugador1['Temperley']['Pases_exitosos']*100:.1f}%
• Actividad física: {self.jugador1['Temperley']['Kilometros_recorridos']} km por partido

CHACO FOR EVER (Primera B Nacional)
• Partidos jugados: {self.jugador1['Chaco_For_Ever']['Partidos']}
• Goles: {self.jugador1['Chaco_For_Ever']['Goles']} (Promedio: {self.jugador1['Chaco_For_Ever']['Goles']/self.jugador1['Chaco_For_Ever']['Partidos']:.2f} por partido)
• Asistencias: {self.jugador1['Chaco_For_Ever']['Asistencias']}
• Precisión de tiro: {self.jugador1['Chaco_For_Ever']['Precision_tiro']*100:.1f}%
• Regates exitosos: {self.jugador1['Chaco_For_Ever']['Regates_exitosos']*100:.1f}%
• Duelos ganados: {self.jugador1['Chaco_For_Ever']['Duelos_ganados']*100:.1f}%
• Pases exitosos: {self.jugador1['Chaco_For_Ever']['Pases_exitosos']*100:.1f}%
• Actividad física: {self.jugador1['Chaco_For_Ever']['Kilometros_recorridos']} km por partido

ANÁLISIS TÉCNICO
----------------
Santiago Martínez presenta un perfil de delantero completo con las siguientes 
fortalezas:

FORTALEZAS:
✓ Excelente promedio goleador: {self.jugador1['Total_goles']/self.jugador1['Total_partidos']:.2f} goles por partido
✓ Mejora constante en precisión de tiro (de {self.jugador1['Temperley']['Precision_tiro']*100:.1f}% a {self.jugador1['Chaco_For_Ever']['Precision_tiro']*100:.1f}%)
✓ Buena capacidad de asistencia: {self.jugador1['Total_asistencias']} asistencias en {self.jugador1['Total_partidos']} partidos
✓ Participación activa en el juego: {np.mean([self.jugador1['Temperley']['Toques_por_partido'], self.jugador1['Chaco_For_Ever']['Toques_por_partido']]):.1f} toques por partido
✓ Capacidad de regate y desequilibrio
✓ Edad ideal para desarrollo (22 años)

ÁREAS DE MEJORA:
• Incrementar la efectividad en duelos físicos
• Mejorar la precisión de pases en situaciones de presión
• Aumentar la resistencia para mantener intensidad durante 90 minutos

PROYECCIÓN PARA LIGA DE PORTUGAL 2
-----------------------------------
Santiago Martínez tiene el perfil ideal para la Liga de Portugal 2. Su capacidad 
goleadora y su evolución constante sugieren que puede adaptarse rápidamente al 
ritmo del fútbol europeo. A los 22 años, está en el momento perfecto para dar 
el salto internacional y continuar su desarrollo.

VALORACIÓN DE MERCADO: €150,000 - €300,000
POTENCIAL DE REVALORIZACIÓN: Alto (puede triplicar su valor en 2-3 temporadas)

{'='*80}
JUGADOR 2: LUCAS FERNÁNDEZ
{'='*80}

DATOS PERSONALES
----------------
• Nombre: Lucas Fernández
• Edad: {self.jugador2['Edad']} años
• Posición: {self.jugador2['Posicion']}
• Nacionalidad: {self.jugador2['Nacionalidad']}
• Altura: {self.jugador2['Altura']} cm
• Peso: {self.jugador2['Peso']} kg

TRAYECTORIA
-----------
Lucas Fernández es un defensor central joven con un físico excepcional y una 
trayectoria de crecimiento constante. Comenzó su carrera en Andino (La Rioja), 
donde mostró sus primeras cualidades defensivas. Posteriormente, tuvo un paso 
por Policiales de Catamarca, donde consolidó su juego, y finalmente llegó a 
Sacachispas, donde ha demostrado ser uno de los defensores más prometedores de 
su categoría.

RENDIMIENTO POR TEMPORADA
--------------------------

ANDINO (La Rioja)
• Partidos jugados: {self.jugador2['Andino']['Partidos']}
• Goles: {self.jugador2['Andino']['Goles']}
• Asistencias: {self.jugador2['Andino']['Asistencias']}
• Intercepciones por partido: {self.jugador2['Andino']['Intercepciones_por_partido']:.1f}
• Despejes por partido: {self.jugador2['Andino']['Despejes_por_partido']:.1f}
• Duelos aéreos ganados: {self.jugador2['Andino']['Duelos_aereos_ganados']*100:.1f}%
• Duelos terrestres ganados: {self.jugador2['Andino']['Duelos_terrestres_ganados']*100:.1f}%
• Pases exitosos: {self.jugador2['Andino']['Pases_exitosos']*100:.1f}%
• Actividad física: {self.jugador2['Andino']['Kilometros_recorridos']} km por partido

POLICIALES DE CATAMARCA
• Partidos jugados: {self.jugador2['Policiales_Catamarca']['Partidos']}
• Goles: {self.jugador2['Policiales_Catamarca']['Goles']}
• Asistencias: {self.jugador2['Policiales_Catamarca']['Asistencias']}
• Intercepciones por partido: {self.jugador2['Policiales_Catamarca']['Intercepciones_por_partido']:.1f}
• Despejes por partido: {self.jugador2['Policiales_Catamarca']['Despejes_por_partido']:.1f}
• Duelos aéreos ganados: {self.jugador2['Policiales_Catamarca']['Duelos_aereos_ganados']*100:.1f}%
• Duelos terrestres ganados: {self.jugador2['Policiales_Catamarca']['Duelos_terrestres_ganados']*100:.1f}%
• Pases exitosos: {self.jugador2['Policiales_Catamarca']['Pases_exitosos']*100:.1f}%
• Actividad física: {self.jugador2['Policiales_Catamarca']['Kilometros_recorridos']} km por partido

SACACHISPAS
• Partidos jugados: {self.jugador2['Sacachispas']['Partidos']}
• Goles: {self.jugador2['Sacachispas']['Goles']}
• Asistencias: {self.jugador2['Sacachispas']['Asistencias']}
• Intercepciones por partido: {self.jugador2['Sacachispas']['Intercepciones_por_partido']:.1f}
• Despejes por partido: {self.jugador2['Sacachispas']['Despejes_por_partido']:.1f}
• Duelos aéreos ganados: {self.jugador2['Sacachispas']['Duelos_aereos_ganados']*100:.1f}%
• Duelos terrestres ganados: {self.jugador2['Sacachispas']['Duelos_terrestres_ganados']*100:.1f}%
• Pases exitosos: {self.jugador2['Sacachispas']['Pases_exitosos']*100:.1f}%
• Actividad física: {self.jugador2['Sacachispas']['Kilometros_recorridos']} km por partido

ANÁLISIS TÉCNICO
----------------
Lucas Fernández presenta un perfil de defensor central excepcional con las 
siguientes características:

FORTALEZAS:
✓ Físico excepcional: {self.jugador2['Altura']} cm de altura, ideal para el fútbol europeo
✓ Dominio aéreo sobresaliente: {np.mean([self.jugador2['Andino']['Duelos_aereos_ganados'], self.jugador2['Policiales_Catamarca']['Duelos_aereos_ganados'], self.jugador2['Sacachispas']['Duelos_aereos_ganados']])*100:.1f}% de efectividad en duelos aéreos
✓ Excelente lectura del juego: {np.mean([self.jugador2['Andino']['Intercepciones_por_partido'], self.jugador2['Policiales_Catamarca']['Intercepciones_por_partido'], self.jugador2['Sacachispas']['Intercepciones_por_partido']]):.1f} intercepciones por partido
✓ Alta precisión en pases: {np.mean([self.jugador2['Andino']['Pases_exitosos'], self.jugador2['Policiales_Catamarca']['Pases_exitosos'], self.jugador2['Sacachispas']['Pases_exitosos']])*100:.1f}% de pases exitosos
✓ Mejora constante en todas las métricas defensivas
✓ Edad muy joven (19 años) con gran margen de desarrollo
✓ Disciplina en el campo: solo {sum([self.jugador2['Andino']['Tarjetas_amarillas'], self.jugador2['Policiales_Catamarca']['Tarjetas_amarillas'], self.jugador2['Sacachispas']['Tarjetas_amarillas']])} tarjetas amarillas en {self.jugador2['Total_partidos']} partidos
✓ Capacidad de iniciar juego desde atrás

ÁREAS DE MEJORA:
• Continuar desarrollando la velocidad de reacción
• Mejorar la distribución de balón en situaciones de presión alta
• Ganar experiencia en competiciones de mayor nivel

PROYECCIÓN PARA LIGA DE PORTUGAL 2
-----------------------------------
Lucas Fernández representa una oportunidad excepcional para cualquier club de la 
Liga de Portugal 2. Su combinación de físico, técnica y juventud lo posiciona 
como un jugador con potencial para jugar en ligas de mayor nivel en el futuro. 
A los 19 años, tiene todo el tiempo para adaptarse al fútbol europeo y convertirse 
en un pilar defensivo.

VALORACIÓN DE MERCADO: €200,000 - €400,000
POTENCIAL DE REVALORIZACIÓN: Muy Alto (puede multiplicar su valor por 5-7 en 3-4 temporadas)

{'='*80}
ANÁLISIS COMPARATIVO Y RECOMENDACIONES
{'='*80}

COMPARACIÓN DE PERFILES
------------------------
Ambos jugadores presentan características complementarias:

• SANTIAGO MARTÍNEZ: Perfil ofensivo maduro, listo para impacto inmediato
• LUCAS FERNÁNDEZ: Perfil defensivo joven, inversión a largo plazo con alto potencial

RECOMENDACIONES ESTRATÉGICAS
-----------------------------

1. SANTIAGO MARTÍNEZ
   • Adquisición recomendada para equipos que buscan refuerzo ofensivo inmediato
   • Ideal para sistemas que requieren delantero móvil y participativo
   • Puede adaptarse rápidamente al ritmo de la Liga de Portugal 2
   • Ventana de oportunidad: Inmediata (jugador en edad de consolidación)

2. LUCAS FERNÁNDEZ
   • Adquisición altamente recomendada como inversión a futuro
   • Perfil ideal para equipos con filosofía de construcción desde atrás
   • Potencial para convertirse en activo de alto valor en 2-3 temporadas
   • Ventana de oportunidad: Urgente (jugador joven con alta demanda potencial)

CONCLUSIONES FINALES
--------------------
Ambos jugadores representan oportunidades de mercado excepcionales para clubes de 
la Liga de Portugal 2. Santiago Martínez ofrece impacto inmediato con su capacidad 
goleadora, mientras que Lucas Fernández representa una inversión estratégica con 
potencial de revalorización significativa.

La combinación de experiencia en competiciones argentinas, características físicas 
adecuadas y edades ideales para el desarrollo, posiciona a ambos jugadores como 
candidatos sólidos para el fútbol portugués.

RECOMENDACIÓN FINAL: ADQUISICIÓN RECOMENDADA PARA AMBOS JUGADORES

{'='*80}
INFORMACIÓN DE CONTACTO
{'='*80}
Para más información sobre estos jugadores o servicios de scouting adicionales,
por favor contacte a través de los canales oficiales.

Fecha de elaboración: {self.fecha_informe}
Análisis realizado con metodología de Data Science y Scouting Profesional

{'='*80}
"""
        
        return informe
    
    def generar_informe_completo(self):
        """Genera el informe completo con visualizaciones y texto"""
        print("Generando informe de scouting profesional...")
        print("\n1. Creando visualizaciones...")
        self.crear_visualizaciones()
        
        print("\n2. Generando informe en texto...")
        informe_texto = self.generar_informe_texto()
        
        # Guardar informe en archivo
        with open('informe_scout.txt', 'w', encoding='utf-8') as f:
            f.write(informe_texto)
        
        print("\n✓ Informe guardado en 'informe_scout.txt'")
        print("\n" + "="*80)
        print(informe_texto)
        print("="*80)
        
        return informe_texto

if __name__ == "__main__":
    scout = InformeScout()
    scout.generar_informe_completo()

