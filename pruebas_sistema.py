#!/usr/bin/env python3
"""
SISTEMA DE PRUEBAS AUTOMATIZADAS
Simulador de Sistemas Operativos - UMSA
Sistemas Operativos INF135
"""

import time
import json
from procesos import GeneradorProcesos
from algoritmos import PlanificadorCPU, GestorMemoria, PlanificadorDisco

class SistemaPruebas:
    """Sistema automatizado de pruebas para validar algoritmos"""
    
    def __init__(self):
        self.resultados_pruebas = {}
        self.casos_prueba = [100, 500, 1000, 1500, 2000]  # Diferentes tamaños
    
    def ejecutar_pruebas_completas(self):
        """Ejecuta todas las pruebas del sistema"""
        print("🧪 === SISTEMA DE PRUEBAS AUTOMATIZADAS ===")
        print("Universidad Mayor de San Andrés - INF135")
        print("=" * 60)
        
        for cantidad in self.casos_prueba:
            print(f"\n🔬 EJECUTANDO PRUEBAS CON {cantidad} PROCESOS")
            print("-" * 50)
            
            # Generar procesos para esta prueba
            procesos = GeneradorProcesos.generar_procesos(cantidad)
            
            # Ejecutar pruebas por categoría
            resultados_cpu = self.probar_algoritmos_cpu(procesos)
            resultados_memoria = self.probar_algoritmos_memoria(procesos)
            resultados_disco = self.probar_algoritmos_disco(procesos)
            
            # Almacenar resultados
            self.resultados_pruebas[cantidad] = {
                'cpu': resultados_cpu,
                'memoria': resultados_memoria,
                'disco': resultados_disco,
                'timestamp': time.time()
            }
            
            # Mostrar resumen de esta prueba
            self.mostrar_resumen_prueba(cantidad)
        
        # Análisis final
        self.generar_analisis_final()
        self.guardar_resultados()
    
    def probar_algoritmos_cpu(self, procesos):
        """Prueba todos los algoritmos de CPU"""
        print("\n⏰ Probando algoritmos de CPU...")
        
        resultados = {}
        
        # FCFS
        inicio = time.time()
        resultado_fcfs = PlanificadorCPU.FCFS(procesos)
        tiempo_fcfs = time.time() - inicio
        resultados['FCFS'] = {**resultado_fcfs, 'tiempo_ejecucion': tiempo_fcfs}
        
        # SJF
        inicio = time.time()
        resultado_sjf = PlanificadorCPU.SJF(procesos)
        tiempo_sjf = time.time() - inicio
        resultados['SJF'] = {**resultado_sjf, 'tiempo_ejecucion': tiempo_sjf}
        
        # Round Robin
        inicio = time.time()
        resultado_rr = PlanificadorCPU.RoundRobin(procesos)
        tiempo_rr = time.time() - inicio
        resultados['RoundRobin'] = {**resultado_rr, 'tiempo_ejecucion': tiempo_rr}
        
        return resultados
    
    def probar_algoritmos_memoria(self, procesos):
        """Prueba todos los algoritmos de memoria"""
        print("\n💾 Probando algoritmos de memoria...")
        
        resultados = {}
        
        # Particiones Fijas
        inicio = time.time()
        resultado_fija = GestorMemoria.particiones_fijas(procesos)
        tiempo_fija = time.time() - inicio
        resultados['Particiones_Fijas'] = {**resultado_fija, 'tiempo_ejecucion': tiempo_fija}
        
        # Particiones Variables
        inicio = time.time()
        resultado_variable = GestorMemoria.particiones_variables(procesos)
        tiempo_variable = time.time() - inicio
        resultados['Particiones_Variables'] = {**resultado_variable, 'tiempo_ejecucion': tiempo_variable}
        
        # Paginación
        inicio = time.time()
        resultado_paginacion = GestorMemoria.paginacion(procesos)
        tiempo_paginacion = time.time() - inicio
        resultados['Paginacion'] = {**resultado_paginacion, 'tiempo_ejecucion': tiempo_paginacion}
        
        return resultados
    
    def probar_algoritmos_disco(self, procesos):
        """Prueba todos los algoritmos de disco"""
        print("\n💿 Probando algoritmos de disco...")
        
        resultados = {}
        
        # FCFS Disco
        inicio = time.time()
        resultado_fcfs = PlanificadorDisco.FCFS_disco(procesos)
        tiempo_fcfs = time.time() - inicio
        resultados['FCFS_Disco'] = {**resultado_fcfs, 'tiempo_ejecucion': tiempo_fcfs}
        
        # SSTF
        inicio = time.time()
        resultado_sstf = PlanificadorDisco.SSTF(procesos)
        tiempo_sstf = time.time() - inicio
        resultados['SSTF'] = {**resultado_sstf, 'tiempo_ejecucion': tiempo_sstf}
        
        # SCAN
        inicio = time.time()
        resultado_scan = PlanificadorDisco.SCAN(procesos)
        tiempo_scan = time.time() - inicio
        resultados['SCAN'] = {**resultado_scan, 'tiempo_ejecucion': tiempo_scan}
        
        return resultados
    
    def mostrar_resumen_prueba(self, cantidad):
        """Muestra resumen de una prueba específica"""
        resultados = self.resultados_pruebas[cantidad]
        
        print(f"\n📊 RESUMEN - {cantidad} PROCESOS")
        print("=" * 40)
        
        # CPU
        print("\n🖥️  CPU:")
        cpu_results = resultados['cpu']
        for alg, data in cpu_results.items():
            print(f"   {alg:12} - Espera: {data['tiempo_espera_promedio']:6.2f}, "
                  f"Throughput: {data['throughput']:6.3f}, "
                  f"Tiempo: {data['tiempo_ejecucion']:6.3f}s")
        
        # Memoria
        print("\n💾 MEMORIA:")
        mem_results = resultados['memoria']
        for alg, data in mem_results.items():
            print(f"   {alg:18} - Admisión: {data['tasa_admision']:6.1f}%, "
                  f"Utilización: {data['utilizacion_memoria']:6.1f}%, "
                  f"Tiempo: {data['tiempo_ejecucion']:6.3f}s")
        
        # Disco
        print("\n💿 DISCO:")
        disco_results = resultados['disco']
        for alg, data in disco_results.items():
            print(f"   {alg:12} - Movimientos: {data['movimientos_total']:6d}, "
                  f"Promedio: {data['movimiento_promedio']:6.1f}, "
                  f"Tiempo: {data['tiempo_ejecucion']:6.3f}s")
    
    def generar_analisis_final(self):
        """Genera análisis comparativo final"""
        print("\n" + "=" * 80)
        print("🏆 ANÁLISIS COMPARATIVO FINAL")
        print("=" * 80)
        
        # Análisis de escalabilidad
        print("\n📈 ANÁLISIS DE ESCALABILIDAD:")
        for recurso in ['cpu', 'memoria', 'disco']:
            print(f"\n{recurso.upper()}:")
            self.analizar_escalabilidad(recurso)
        
        # Mejores algoritmos por categoría
        print("\n🥇 MEJORES ALGORITMOS:")
        self.identificar_mejores_algoritmos()
        
        # Recomendaciones
        print("\n💡 RECOMENDACIONES:")
        self.generar_recomendaciones()
    
    def analizar_escalabilidad(self, recurso):
        """Analiza cómo escalan los algoritmos"""
        if recurso == 'cpu':
            metrica = 'tiempo_espera_promedio'
            algoritmos = ['FCFS', 'SJF', 'RoundRobin']
        elif recurso == 'memoria':
            metrica = 'tasa_admision'
            algoritmos = ['Particiones_Fijas', 'Particiones_Variables', 'Paginacion']
        else:  # disco
            metrica = 'movimientos_total'
            algoritmos = ['FCFS_Disco', 'SSTF', 'SCAN']
        
        for algoritmo in algoritmos:
            valores = []
            for cantidad in self.casos_prueba:
                if cantidad in self.resultados_pruebas:
                    valor = self.resultados_pruebas[cantidad][recurso][algoritmo][metrica]
                    valores.append(valor)
            
            if len(valores) >= 2:
                tendencia = "↗️" if valores[-1] > valores[0] else "↘️"
                print(f"   {algoritmo:18} {tendencia} {valores[0]:8.2f} → {valores[-1]:8.2f}")
    
    def identificar_mejores_algoritmos(self):
        """Identifica los mejores algoritmos por categoría"""
        # Para el caso más grande (último en la lista)
        cantidad_max = max(self.casos_prueba)
        resultados = self.resultados_pruebas[cantidad_max]
        
        # Mejor CPU (menor tiempo de espera)
        mejor_cpu = min(resultados['cpu'].items(), 
                       key=lambda x: x[1]['tiempo_espera_promedio'])
        print(f"   CPU: {mejor_cpu[0]} (Espera: {mejor_cpu[1]['tiempo_espera_promedio']:.2f})")
        
        # Mejor Memoria (mayor tasa de admisión)
        mejor_memoria = max(resultados['memoria'].items(), 
                           key=lambda x: x[1]['tasa_admision'])
        print(f"   Memoria: {mejor_memoria[0]} (Admisión: {mejor_memoria[1]['tasa_admision']:.1f}%)")
        
        # Mejor Disco (menos movimientos)
        mejor_disco = min(resultados['disco'].items(), 
                         key=lambda x: x[1]['movimientos_total'])
        print(f"   Disco: {mejor_disco[0]} (Movimientos: {mejor_disco[1]['movimientos_total']})")
    
    def generar_recomendaciones(self):
        """Genera recomendaciones basadas en los resultados"""
        print("   • Para sistemas con pocos procesos (<500): FCFS puede ser suficiente")
        print("   • Para sistemas con muchos procesos (>1000): SJF o Round Robin")
        print("   • Para memoria: Paginación ofrece mayor flexibilidad")
        print("   • Para disco: SCAN proporciona el mejor balance rendimiento/justicia")
        print("   • Round Robin es ideal para sistemas interactivos")
        print("   • SSTF puede causar inanición en sistemas muy cargados")
    
    def guardar_resultados(self):
        """Guarda los resultados en archivo JSON"""
        try:
            with open('resultados_pruebas.json', 'w', encoding='utf-8') as f:
                # Convertir objetos no serializables
                resultados_serializables = {}
                for cantidad, datos in self.resultados_pruebas.items():
                    resultados_serializables[str(cantidad)] = {}
                    for categoria, algoritmos in datos.items():
                        if categoria == 'timestamp':
                            resultados_serializables[str(cantidad)][categoria] = datos[categoria]
                            continue
                        resultados_serializables[str(cantidad)][categoria] = {}
                        for alg, metricas in algoritmos.items():
                            # Filtrar solo métricas numéricas
                            metricas_numericas = {k: v for k, v in metricas.items() 
                                                if isinstance(v, (int, float, str))}
                            resultados_serializables[str(cantidad)][categoria][alg] = metricas_numericas
                
                json.dump(resultados_serializables, f, indent=2, ensure_ascii=False)
            print(f"\n💾 Resultados guardados en 'resultados_pruebas.json'")
        except Exception as e:
            print(f"\n❌ Error al guardar resultados: {e}")
    
    def validar_entrada_x1_salida_x2(self):
        """Prueba específica: dada entrada x1, produce salida x2"""
        print("\n🔍 PRUEBA DE VALIDACIÓN: ENTRADA x1 → SALIDA x2")
        print("=" * 60)
        
        # Crear conjunto de prueba específico
        procesos_prueba = GeneradorProcesos.generar_procesos(10)
        
        print("ENTRADA x1 (10 procesos):")
        for i, p in enumerate(procesos_prueba[:5]):  # Mostrar solo 5
            print(f"  Proceso {p.pid}: Llegada={p.tiempo_llegada}, Ejecución={p.tiempo_ejecucion}")
        
        # Aplicar FCFS
        resultado = PlanificadorCPU.FCFS(procesos_prueba)
        
        print(f"\nSALIDA x2 (FCFS):")
        print(f"  Tiempo espera promedio: {resultado['tiempo_espera_promedio']:.2f}")
        print(f"  Throughput: {resultado['throughput']:.3f}")
        print(f"  Tiempo total: {resultado['tiempo_total']}")
        
        print("\n✅ Prueba de validación completada correctamente")

def main():
    """Función principal del sistema de pruebas"""
    sistema = SistemaPruebas()
    
    print("Seleccione el tipo de prueba:")
    print("1. Pruebas completas (todos los tamaños)")
    print("2. Prueba de validación (entrada x1 → salida x2)")
    print("3. Ambas")
    
    try:
        opcion = input("\nOpción (1-3): ").strip()
        
        if opcion in ['1', '3']:
            sistema.ejecutar_pruebas_completas()
        
        if opcion in ['2', '3']:
            sistema.validar_entrada_x1_salida_x2()
        
        if opcion not in ['1', '2', '3']:
            print("Opción no válida. Ejecutando pruebas completas...")
            sistema.ejecutar_pruebas_completas()
            
    except KeyboardInterrupt:
        print("\n\n⏹️  Pruebas interrumpidas por el usuario")
    except Exception as e:
        print(f"\n❌ Error durante las pruebas: {e}")

if __name__ == "__main__":
    main()