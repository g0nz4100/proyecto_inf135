from procesos import GeneradorProcesos
from algoritmos import PlanificadorCPU, GestorMemoria, PlanificadorDisco
import random

def main():
    print("=== SIMULADOR DE SISTEMAS OPERATIVOS - UMSA ===")
    print("Generando 1000 procesos para análisis completo...")
    
    # Generar procesos (mínimo 1000 según especificaciones)
    procesos = GeneradorProcesos.generar_procesos(1000)
    
    # Mostrar algunos procesos
    GeneradorProcesos.mostrar_procesos(procesos, 5)
    
    print(f"\nTotal de procesos generados: {len(procesos)}")
    
    # === ALGORITMOS DE CPU (3 algoritmos) ===
    print("\n" + "="*60)
    resultado_fcfs = PlanificadorCPU.FCFS(procesos)
    
    print("\n" + "="*60)
    resultado_sjf = PlanificadorCPU.SJF(procesos)
    
    print("\n" + "="*60)
    resultado_rr = PlanificadorCPU.RoundRobin(procesos)
    
    # === ALGORITMOS DE MEMORIA (3 algoritmos) ===
    print("\n" + "="*60)
    memoria_fija = GestorMemoria.particiones_fijas(procesos)
    
    print("\n" + "="*60)
    memoria_variable = GestorMemoria.particiones_variables(procesos)
    
    print("\n" + "="*60)
    memoria_paginacion = GestorMemoria.paginacion(procesos)
    
    # === ALGORITMOS DE DISCO (3 algoritmos) ===
    print("\n" + "="*60)
    disco_fcfs = PlanificadorDisco.FCFS_disco(procesos)
    
    print("\n" + "="*60)
    disco_sstf = PlanificadorDisco.SSTF(procesos)
    
    print("\n" + "="*60)
    disco_scan = PlanificadorDisco.SCAN(procesos)
    
    # === COMPARACIÓN FINAL Y ANÁLISIS ===
    print("\n" + "="*80)
    print("=== ANÁLISIS COMPARATIVO DE ALGORITMOS ===")
    print("\n🖥️  PROCESADOR:")
    print(f"   FCFS:       Espera={resultado_fcfs['tiempo_espera_promedio']:.2f}, Throughput={resultado_fcfs['throughput']:.3f}")
    print(f"   SJF:        Espera={resultado_sjf['tiempo_espera_promedio']:.2f}, Throughput={resultado_sjf['throughput']:.3f}")
    print(f"   Round Robin: Espera={resultado_rr['tiempo_espera_promedio']:.2f}, Throughput={resultado_rr['throughput']:.3f}")
    
    print("\n💾 MEMORIA:")
    print(f"   Fija:       Admisión={memoria_fija['tasa_admision']:.1f}%, Utilización={memoria_fija['utilizacion_memoria']:.1f}%")
    print(f"   Variable:   Admisión={memoria_variable['tasa_admision']:.1f}%, Utilización={memoria_variable['utilizacion_memoria']:.1f}%")
    print(f"   Paginación: Admisión={memoria_paginacion['tasa_admision']:.1f}%, Fallos={memoria_paginacion['fallos_pagina']}")
    
    print("\n💿 DISCO:")
    print(f"   FCFS: Movimientos={disco_fcfs['movimientos_total']}, Promedio={disco_fcfs['movimiento_promedio']:.1f}")
    print(f"   SSTF: Movimientos={disco_sstf['movimientos_total']}, Promedio={disco_sstf['movimiento_promedio']:.1f}")
    print(f"   SCAN: Movimientos={disco_scan['movimientos_total']}, Promedio={disco_scan['movimiento_promedio']:.1f}")
    
    # Recomendaciones
    mejor_cpu = min([('FCFS', resultado_fcfs), ('SJF', resultado_sjf), ('RR', resultado_rr)], 
                   key=lambda x: x[1]['tiempo_espera_promedio'])
    mejor_disco = min([('FCFS', disco_fcfs), ('SSTF', disco_sstf), ('SCAN', disco_scan)], 
                     key=lambda x: x[1]['movimientos_total'])
    
    print("\n🏆 RECOMENDACIONES:")
    print(f"   Mejor CPU: {mejor_cpu[0]} (menor tiempo de espera)")
    print(f"   Mejor Disco: {mejor_disco[0]} (menos movimientos)")
    print(f"   Mejor Memoria: Variable (mayor flexibilidad)")

if __name__ == "__main__":
    main()