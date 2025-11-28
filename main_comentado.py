"""
SIMULADOR DE SISTEMAS OPERATIVOS - UMSA
========================================
Proyecto de Sistemas Operativos INF-135
Implementa y compara algoritmos de planificación de CPU, gestión de memoria y disco.

Autor: [Tu Nombre]
Fecha: [Fecha]
Versión: 1.0
"""

# Importación de módulos del proyecto
from procesos import GeneradorProcesos
from algoritmos import PlanificadorCPU, GestorMemoria, PlanificadorDisco
import random

def main():
    """
    Función principal del simulador.
    
    Ejecuta la simulación completa de algoritmos de SO:
    - Genera 1000 procesos según especificaciones del proyecto
    - Ejecuta 3 algoritmos de CPU (FCFS, SJF, Round Robin)
    - Ejecuta 3 algoritmos de memoria (Fija, Variable, Paginación)
    - Ejecuta 3 algoritmos de disco (FCFS, SSTF, SCAN)
    - Compara resultados y genera recomendaciones
    """
    
    # ========== INICIALIZACIÓN ==========
    print("=== SIMULADOR DE SISTEMAS OPERATIVOS - UMSA ===")
    print("Generando 1000 procesos para análisis completo...")
    
    # Generar procesos (mínimo 1000 según especificaciones del proyecto)
    procesos = GeneradorProcesos.generar_procesos(1000)
    
    # Mostrar muestra de procesos generados para verificación
    GeneradorProcesos.mostrar_procesos(procesos, 5)
    
    print(f"\nTotal de procesos generados: {len(procesos)}")
    
    # ========== ALGORITMOS DE PLANIFICACIÓN DE CPU ==========
    # Requisito: Implementar mínimo 3 algoritmos de CPU
    
    print("\n" + "="*60)
    print("EJECUTANDO ALGORITMOS DE CPU...")
    
    # 1. First Come First Served - Orden de llegada
    resultado_fcfs = PlanificadorCPU.FCFS(procesos)
    
    print("\n" + "="*60)
    # 2. Shortest Job First - Trabajo más corto primero
    resultado_sjf = PlanificadorCPU.SJF(procesos)
    
    print("\n" + "="*60)
    # 3. Round Robin - Tiempo compartido con quantum
    resultado_rr = PlanificadorCPU.RoundRobin(procesos)
    
    # ========== ALGORITMOS DE GESTIÓN DE MEMORIA ==========
    # Requisito: Implementar mínimo 3 algoritmos de memoria
    
    print("\n" + "="*60)
    print("EJECUTANDO ALGORITMOS DE MEMORIA...")
    
    # 1. Particiones Fijas - Memoria dividida en bloques fijos
    memoria_fija = GestorMemoria.particiones_fijas(procesos)
    
    print("\n" + "="*60)
    # 2. Particiones Variables - Memoria asignada dinámicamente
    memoria_variable = GestorMemoria.particiones_variables(procesos)
    
    print("\n" + "="*60)
    # 3. Paginación - Memoria dividida en páginas
    memoria_paginacion = GestorMemoria.paginacion(procesos)
    
    # ========== ALGORITMOS DE PLANIFICACIÓN DE DISCO ==========
    # Requisito: Implementar mínimo 3 algoritmos de disco
    
    print("\n" + "="*60)
    print("EJECUTANDO ALGORITMOS DE DISCO...")
    
    # 1. FCFS Disco - Orden de llegada de solicitudes
    disco_fcfs = PlanificadorDisco.FCFS_disco(procesos)
    
    print("\n" + "="*60)
    # 2. SSTF - Shortest Seek Time First
    disco_sstf = PlanificadorDisco.SSTF(procesos)
    
    print("\n" + "="*60)
    # 3. SCAN - Algoritmo del ascensor
    disco_scan = PlanificadorDisco.SCAN(procesos)
    
    # ========== ANÁLISIS COMPARATIVO ==========
    # Generar comparación detallada de todos los algoritmos
    
    print("\n" + "="*80)
    print("=== ANÁLISIS COMPARATIVO DE ALGORITMOS ===")
    
    # Mostrar métricas de CPU
    print("\n🖥️  PROCESADOR:")
    print(f"   FCFS:       Espera={resultado_fcfs['tiempo_espera_promedio']:.2f}, Throughput={resultado_fcfs['throughput']:.3f}")
    print(f"   SJF:        Espera={resultado_sjf['tiempo_espera_promedio']:.2f}, Throughput={resultado_sjf['throughput']:.3f}")
    print(f"   Round Robin: Espera={resultado_rr['tiempo_espera_promedio']:.2f}, Throughput={resultado_rr['throughput']:.3f}")
    
    # Mostrar métricas de memoria
    print("\n💾 MEMORIA:")
    print(f"   Fija:       Admisión={memoria_fija['tasa_admision']:.1f}%, Utilización={memoria_fija['utilizacion_memoria']:.1f}%")
    print(f"   Variable:   Admisión={memoria_variable['tasa_admision']:.1f}%, Utilización={memoria_variable['utilizacion_memoria']:.1f}%")
    print(f"   Paginación: Admisión={memoria_paginacion['tasa_admision']:.1f}%, Fallos={memoria_paginacion['fallos_pagina']}")
    
    # Mostrar métricas de disco
    print("\n💿 DISCO:")
    print(f"   FCFS: Movimientos={disco_fcfs['movimientos_total']}, Promedio={disco_fcfs['movimiento_promedio']:.1f}")
    print(f"   SSTF: Movimientos={disco_sstf['movimientos_total']}, Promedio={disco_sstf['movimiento_promedio']:.1f}")
    print(f"   SCAN: Movimientos={disco_scan['movimientos_total']}, Promedio={disco_scan['movimiento_promedio']:.1f}")
    
    # ========== GENERACIÓN DE RECOMENDACIONES ==========
    # Determinar mejores algoritmos basado en métricas
    
    # Mejor algoritmo de CPU (menor tiempo de espera)
    mejor_cpu = min([('FCFS', resultado_fcfs), ('SJF', resultado_sjf), ('RR', resultado_rr)], 
                   key=lambda x: x[1]['tiempo_espera_promedio'])
    
    # Mejor algoritmo de disco (menos movimientos)
    mejor_disco = min([('FCFS', disco_fcfs), ('SSTF', disco_sstf), ('SCAN', disco_scan)], 
                     key=lambda x: x[1]['movimientos_total'])
    
    # Mostrar recomendaciones finales
    print("\n🏆 RECOMENDACIONES:")
    print(f"   Mejor CPU: {mejor_cpu[0]} (menor tiempo de espera)")
    print(f"   Mejor Disco: {mejor_disco[0]} (menos movimientos)")
    print(f"   Mejor Memoria: Variable (mayor flexibilidad)")

# ========== PUNTO DE ENTRADA DEL PROGRAMA ==========
if __name__ == "__main__":
    """
    Punto de entrada principal.
    Se ejecuta solo cuando el archivo se ejecuta directamente,
    no cuando se importa como módulo.
    """
    main()