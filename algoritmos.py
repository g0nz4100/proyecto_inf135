

import random
from procesos import Proceso

class PlanificadorCPU:
    """Implementa algoritmos de planificación de CPU"""
    
    @staticmethod
    def FCFS(procesos):
        """First-Come, First-Served - El primero en llegar es el primero en ser atendido"""
        # Copiamos la lista para no modificar la original
        procesos_ordenados = procesos.copy()
        
        # Ordenamos por tiempo de llegada
        procesos_ordenados.sort(key=lambda x: x.tiempo_llegada)
        
        # Calculamos tiempos de espera y finalización
        tiempo_actual = 0
        tiempo_espera_total = 0
        tiempo_respuesta_total = 0
        
        print("\n--- EJECUTANDO FCFS ---")
        
        for proceso in procesos_ordenados:
            # Si el proceso llega después del tiempo actual, avanzamos el tiempo
            if tiempo_actual < proceso.tiempo_llegada:
                tiempo_actual = proceso.tiempo_llegada
            
            # Tiempo de espera = tiempo_actual - tiempo_llegada
            tiempo_espera = tiempo_actual - proceso.tiempo_llegada
            proceso.tiempo_espera = tiempo_espera
            tiempo_espera_total += tiempo_espera
            
            # Tiempo de finalización
            tiempo_finalizacion = tiempo_actual + proceso.tiempo_ejecucion
            proceso.tiempo_finalizacion = tiempo_finalizacion
            
            # Tiempo de respuesta = tiempo_finalizacion - tiempo_llegada
            tiempo_respuesta = tiempo_finalizacion - proceso.tiempo_llegada
            tiempo_respuesta_total += tiempo_respuesta
            
            print(f"Proceso {proceso.pid}: Espera={tiempo_espera}, Finaliza={tiempo_finalizacion}")
            
            # Avanzamos el tiempo de reloj
            tiempo_actual = tiempo_finalizacion
        
        # Calculamos métricas
        total_procesos = len(procesos)
        tiempo_espera_promedio = tiempo_espera_total / total_procesos
        tiempo_respuesta_promedio = tiempo_respuesta_total / total_procesos
        throughput = total_procesos / tiempo_actual if tiempo_actual > 0 else 0
        
        print(f"\n--- MÉTRICAS FCFS ---")
        print(f"Tiempo espera promedio: {tiempo_espera_promedio:.2f}")
        print(f"Tiempo respuesta promedio: {tiempo_respuesta_promedio:.2f}")
        print(f"Throughput: {throughput:.2f} procesos/ut")
        print(f"Tiempo total simulación: {tiempo_actual}")
        
        return {
            'algoritmo': 'FCFS',
            'procesos': procesos_ordenados,
            'tiempo_espera_promedio': tiempo_espera_promedio,
            'tiempo_respuesta_promedio': tiempo_respuesta_promedio,
            'throughput': throughput,
            'tiempo_total': tiempo_actual,
            'utilizacion_cpu': (sum(p.tiempo_ejecucion for p in procesos) / tiempo_actual) * 100 if tiempo_actual > 0 else 0
        }
    
    @staticmethod
    def SJF(procesos):
        """Shortest Job First - El trabajo más corto primero"""
        procesos_ordenados = procesos.copy()
        
        # Ordenamos por tiempo de ejecución (el más corto primero)
        procesos_ordenados.sort(key=lambda x: x.tiempo_ejecucion)
        
        tiempo_actual = 0
        tiempo_espera_total = 0
        tiempo_respuesta_total = 0
        
        print("\n--- EJECUTANDO SJF ---")
        
        for proceso in procesos_ordenados:
            if tiempo_actual < proceso.tiempo_llegada:
                tiempo_actual = proceso.tiempo_llegada
            
            tiempo_espera = tiempo_actual - proceso.tiempo_llegada
            tiempo_espera_total += tiempo_espera
            
            tiempo_finalizacion = tiempo_actual + proceso.tiempo_ejecucion
            tiempo_respuesta = tiempo_finalizacion - proceso.tiempo_llegada
            tiempo_respuesta_total += tiempo_respuesta
            
            print(f"Proceso {proceso.pid}: Ejecución={proceso.tiempo_ejecucion}, Espera={tiempo_espera}")
            
            tiempo_actual = tiempo_finalizacion
        
        # Métricas
        total_procesos = len(procesos)
        tiempo_espera_promedio = tiempo_espera_total / total_procesos
        tiempo_respuesta_promedio = tiempo_respuesta_total / total_procesos
        throughput = total_procesos / tiempo_actual if tiempo_actual > 0 else 0
        
        print(f"\n--- MÉTRICAS SJF ---")
        print(f"Tiempo espera promedio: {tiempo_espera_promedio:.2f}")
        print(f"Tiempo respuesta promedio: {tiempo_respuesta_promedio:.2f}")
        print(f"Throughput: {throughput:.2f} procesos/ut")
        
        return {
            'algoritmo': 'SJF',
            'procesos': procesos_ordenados,
            'tiempo_espera_promedio': tiempo_espera_promedio,
            'tiempo_respuesta_promedio': tiempo_respuesta_promedio,
            'throughput': throughput,
            'tiempo_total': tiempo_actual,
            'utilizacion_cpu': (sum(p.tiempo_ejecucion for p in procesos) / tiempo_actual) * 100 if tiempo_actual > 0 else 0
        }
    
    @staticmethod
    def RoundRobin(procesos, quantum=4):
        """Round Robin - Cada proceso recibe un quantum de tiempo"""
        print(f"\n--- EJECUTANDO ROUND ROBIN (Quantum: {quantum}) ---")
        
        # Cola de procesos listos
        cola_listos = procesos.copy()
        cola_listos.sort(key=lambda x: x.tiempo_llegada)
        
        tiempo_actual = 0
        tiempo_espera_total = 0
        tiempo_respuesta_total = 0
        procesos_completados = []
        
        # Crear copia de tiempos de ejecución restantes
        tiempos_restantes = {p.pid: p.tiempo_ejecucion for p in procesos}
        tiempos_primera_ejecucion = {}
        
        cola_circular = []
        
        # Agregar procesos que ya llegaron
        for proceso in cola_listos:
            if proceso.tiempo_llegada <= tiempo_actual:
                cola_circular.append(proceso)
        
        while cola_circular or any(tiempos_restantes[p.pid] > 0 for p in cola_listos):
            # Agregar procesos que llegaron
            for proceso in cola_listos:
                if (proceso.tiempo_llegada <= tiempo_actual and 
                    proceso not in cola_circular and 
                    tiempos_restantes[proceso.pid] > 0):
                    cola_circular.append(proceso)
            
            if not cola_circular:
                tiempo_actual += 1
                continue
            
            proceso_actual = cola_circular.pop(0)
            
            # Primera vez que se ejecuta
            if proceso_actual.pid not in tiempos_primera_ejecucion:
                tiempos_primera_ejecucion[proceso_actual.pid] = tiempo_actual
            
            # Ejecutar por quantum o hasta completar
            tiempo_ejecucion = min(quantum, tiempos_restantes[proceso_actual.pid])
            tiempos_restantes[proceso_actual.pid] -= tiempo_ejecucion
            tiempo_actual += tiempo_ejecucion
            
            print(f"Proceso {proceso_actual.pid}: Ejecutado {tiempo_ejecucion}ut, Restante={tiempos_restantes[proceso_actual.pid]}")
            
            # Si el proceso terminó
            if tiempos_restantes[proceso_actual.pid] == 0:
                tiempo_finalizacion = tiempo_actual
                tiempo_respuesta = tiempo_finalizacion - proceso_actual.tiempo_llegada
                tiempo_espera = tiempo_respuesta - proceso_actual.tiempo_ejecucion
                
                tiempo_espera_total += tiempo_espera
                tiempo_respuesta_total += tiempo_respuesta
                procesos_completados.append(proceso_actual)
            else:
                # Volver a la cola
                cola_circular.append(proceso_actual)
        
        # Métricas
        total_procesos = len(procesos)
        tiempo_espera_promedio = tiempo_espera_total / total_procesos
        tiempo_respuesta_promedio = tiempo_respuesta_total / total_procesos
        throughput = total_procesos / tiempo_actual if tiempo_actual > 0 else 0
        
        print(f"\n--- MÉTRICAS ROUND ROBIN ---")
        print(f"Tiempo espera promedio: {tiempo_espera_promedio:.2f}")
        print(f"Tiempo respuesta promedio: {tiempo_respuesta_promedio:.2f}")
        print(f"Throughput: {throughput:.2f} procesos/ut")
        print(f"Quantum utilizado: {quantum}")
        
        return {
            'algoritmo': 'Round Robin',
            'procesos': procesos_completados,
            'tiempo_espera_promedio': tiempo_espera_promedio,
            'tiempo_respuesta_promedio': tiempo_respuesta_promedio,
            'throughput': throughput,
            'tiempo_total': tiempo_actual,
            'quantum': quantum,
            'utilizacion_cpu': (sum(p.tiempo_ejecucion for p in procesos) / tiempo_actual) * 100 if tiempo_actual > 0 else 0
        }



class GestorMemoria:
    """Implementa algoritmos de gestión de memoria"""
    
    @staticmethod
    def particiones_fijas(procesos, tamano_particion=64):
        """Gestión de memoria con particiones fijas"""
        print(f"\n--- PARTICIONES FIJAS (Tamaño: {tamano_particion}MB) ---")
        
        procesos_admitidos = []
        procesos_rechazados = []
        
        for proceso in procesos:
            if proceso.memoria_requerida <= tamano_particion:
                procesos_admitidos.append(proceso)
                print(f"Proceso {proceso.pid}: {proceso.memoria_requerida}MB -> ADMITIDO")
            else:
                procesos_rechazados.append(proceso)
                print(f"Proceso {proceso.pid}: {proceso.memoria_requerida}MB -> RECHAZADO (excede partición)")
        
        # Métricas
        tasa_admision = len(procesos_admitidos) / len(procesos) * 100
        memoria_utilizada = sum(p.memoria_requerida for p in procesos_admitidos)
        memoria_total_asignada = len(procesos_admitidos) * tamano_particion
        utilizacion_memoria = (memoria_utilizada / memoria_total_asignada) * 100 if memoria_total_asignada > 0 else 0
        
        print(f"\n--- MÉTRICAS MEMORIA ---")
        print(f"Procesos admitidos: {len(procesos_admitidos)}/{len(procesos)}")
        print(f"Tasa de admisión: {tasa_admision:.2f}%")
        print(f"Memoria utilizada: {memoria_utilizada}MB")
        print(f"Utilización de particiones: {utilizacion_memoria:.2f}%")
        
        return {
            'algoritmo': 'Particiones Fijas',
            'admitidos': procesos_admitidos,
            'rechazados': procesos_rechazados,
            'tasa_admision': tasa_admision,
            'utilizacion_memoria': utilizacion_memoria,
            'fragmentacion_interna': (len(procesos_admitidos) * tamano_particion) - memoria_utilizada
        }
    
    @staticmethod
    def particiones_variables(procesos, memoria_total=1024):
        """Gestión de memoria con particiones variables"""
        print(f"\n--- PARTICIONES VARIABLES (Memoria total: {memoria_total}MB) ---")
        
        procesos_admitidos = []
        memoria_disponible = memoria_total
        fragmentacion_externa = 0
        
        # Ordenar procesos por memoria requerida (pequeños primero)
        procesos_ordenados = sorted(procesos, key=lambda x: x.memoria_requerida)
        
        for proceso in procesos_ordenados:
            if proceso.memoria_requerida <= memoria_disponible:
                procesos_admitidos.append(proceso)
                memoria_disponible -= proceso.memoria_requerida
                print(f"Proceso {proceso.pid}: {proceso.memoria_requerida}MB -> ADMITIDO")
            else:
                print(f"Proceso {proceso.pid}: {proceso.memoria_requerida}MB -> RECHAZADO (memoria insuficiente)")
                break  # No más procesos pueden entrar
        
        fragmentacion_externa = memoria_disponible
        
        # Métricas
        tasa_admision = len(procesos_admitidos) / len(procesos) * 100
        memoria_utilizada = memoria_total - memoria_disponible
        utilizacion_memoria = (memoria_utilizada / memoria_total) * 100
        
        print(f"\n--- MÉTRICAS MEMORIA ---")
        print(f"Procesos admitidos: {len(procesos_admitidos)}/{len(procesos)}")
        print(f"Tasa de admisión: {tasa_admision:.2f}%")
        print(f"Memoria utilizada: {memoria_utilizada}MB/{memoria_total}MB")
        print(f"Utilización de memoria: {utilizacion_memoria:.2f}%")
        print(f"Fragmentación externa: {fragmentacion_externa}MB")
        
        return {
            'algoritmo': 'Particiones Variables',
            'admitidos': procesos_admitidos,
            'rechazados': procesos_ordenados[len(procesos_admitidos):],
            'tasa_admision': tasa_admision,
            'utilizacion_memoria': utilizacion_memoria,
            'fragmentacion_externa': fragmentacion_externa
        }
    
    @staticmethod
    def paginacion(procesos, tamano_pagina=4, marcos_disponibles=256):
        """Gestión de memoria por paginación"""
        print(f"\n--- PAGINACIÓN (Página: {tamano_pagina}MB, Marcos: {marcos_disponibles}) ---")
        
        procesos_admitidos = []
        marcos_usados = 0
        fallos_pagina = 0
        
        for proceso in procesos:
            # Calcular páginas necesarias
            paginas_necesarias = (proceso.memoria_requerida + tamano_pagina - 1) // tamano_pagina
            
            if marcos_usados + paginas_necesarias <= marcos_disponibles:
                procesos_admitidos.append(proceso)
                marcos_usados += paginas_necesarias
                # Simular algunos fallos de página
                fallos_pagina += random.randint(0, paginas_necesarias)
                print(f"Proceso {proceso.pid}: {proceso.memoria_requerida}MB -> {paginas_necesarias} páginas -> ADMITIDO")
            else:
                print(f"Proceso {proceso.pid}: {proceso.memoria_requerida}MB -> RECHAZADO (marcos insuficientes)")
        
        # Métricas
        tasa_admision = len(procesos_admitidos) / len(procesos) * 100
        utilizacion_marcos = (marcos_usados / marcos_disponibles) * 100
        
        print(f"\n--- MÉTRICAS PAGINACIÓN ---")
        print(f"Procesos admitidos: {len(procesos_admitidos)}/{len(procesos)}")
        print(f"Tasa de admisión: {tasa_admision:.2f}%")
        print(f"Marcos utilizados: {marcos_usados}/{marcos_disponibles}")
        print(f"Utilización de marcos: {utilizacion_marcos:.2f}%")
        print(f"Fallos de página: {fallos_pagina}")
        
        return {
            'algoritmo': 'Paginación',
            'admitidos': procesos_admitidos,
            'rechazados': procesos[len(procesos_admitidos):],
            'tasa_admision': tasa_admision,
            'utilizacion_memoria': utilizacion_marcos,
            'fallos_pagina': fallos_pagina,
            'marcos_usados': marcos_usados
        }
        
class PlanificadorDisco:
    
    @staticmethod
    def FCFS_disco(procesos, posicion_inicial_cabezal=50):
        """First-Come, First-Served para disco"""
        print(f"\n--- FCFS DISCO (Posición inicial: {posicion_inicial_cabezal}) ---")
        
        movimientos_total = 0
        posicion_actual = posicion_inicial_cabezal
        
        for proceso in procesos:
            if proceso.operaciones_disco > 0:
                # Simulamos que cada proceso tiene una pista diferente
                pista_destino = random.randint(0, 199)  # 200 pistas
                distancia = abs(posicion_actual - pista_destino)
                movimientos_total += distancia
                posicion_actual = pista_destino
                
                print(f"Proceso {proceso.pid}: {pista_destino} (distancia: {distancia})")
        
        print(f"\n--- MÉTRICAS DISCO FCFS ---")
        print(f"Movimientos totales del cabezal: {movimientos_total}")
        print(f"Promedio por operación: {movimientos_total/len(procesos):.2f}")
        
        return {
            'algoritmo': 'FCFS Disco',
            'movimientos_total': movimientos_total,
            'movimiento_promedio': movimientos_total / len(procesos) if procesos else 0,
            'tiempo_acceso_promedio': movimientos_total * 0.1
        }
    
    @staticmethod
    def SSTF(procesos, posicion_inicial_cabezal=50):
        """Shortest Seek Time First para disco"""
        print(f"\n--- SSTF DISCO (Posición inicial: {posicion_inicial_cabezal}) ---")
        
        movimientos_total = 0
        posicion_actual = posicion_inicial_cabezal
        procesos_pendientes = procesos.copy()
        
        while procesos_pendientes:
            # Encontrar el proceso más cercano
            proceso_cercano = None
            distancia_minima = float('inf')
            
            for proceso in procesos_pendientes:
                if proceso.operaciones_disco > 0:
                    pista_destino = random.randint(0, 199)
                    distancia = abs(posicion_actual - pista_destino)
                    if distancia < distancia_minima:
                        distancia_minima = distancia
                        proceso_cercano = proceso
            
            if proceso_cercano:
                movimientos_total += distancia_minima
                posicion_actual = pista_destino
                procesos_pendientes.remove(proceso_cercano)
                print(f"Proceso {proceso_cercano.pid}: {pista_destino} (distancia: {distancia_minima})")
            else:
                break
        
        print(f"\n--- MÉTRICAS DISCO SSTF ---")
        print(f"Movimientos totales del cabezal: {movimientos_total}")
        print(f"Promedio por operación: {movimientos_total/len(procesos):.2f}")
        
        return {
            'algoritmo': 'SSTF Disco',
            'movimientos_total': movimientos_total,
            'movimiento_promedio': movimientos_total / len(procesos) if procesos else 0,
            'tiempo_acceso_promedio': movimientos_total * 0.1
        }
    
    @staticmethod
    def SCAN(procesos, posicion_inicial_cabezal=50, direccion_inicial='arriba'):
        """SCAN (Algoritmo del Ascensor) para disco"""
        print(f"\n--- SCAN DISCO (Posición inicial: {posicion_inicial_cabezal}, Dirección: {direccion_inicial}) ---")
        
        # Generar pistas para cada proceso
        pistas_procesos = [(p, random.randint(0, 199)) for p in procesos if p.operaciones_disco > 0]
        pistas_procesos.sort(key=lambda x: x[1])
        
        movimientos_total = 0
        posicion_actual = posicion_inicial_cabezal
        
        # Dividir en pistas menores y mayores
        menores = [(p, pista) for p, pista in pistas_procesos if pista < posicion_actual]
        mayores = [(p, pista) for p, pista in pistas_procesos if pista >= posicion_actual]
        
        orden_ejecucion = []
        
        if direccion_inicial == 'arriba':
            # Primero hacia arriba
            for proceso, pista in mayores:
                distancia = abs(posicion_actual - pista)
                movimientos_total += distancia
                posicion_actual = pista
                orden_ejecucion.append((proceso, pista, distancia))
                print(f"Proceso {proceso.pid}: Pista {pista} (distancia: {distancia})")
            
            # Luego hacia abajo
            menores.reverse()
            for proceso, pista in menores:
                distancia = abs(posicion_actual - pista)
                movimientos_total += distancia
                posicion_actual = pista
                orden_ejecucion.append((proceso, pista, distancia))
                print(f"Proceso {proceso.pid}: Pista {pista} (distancia: {distancia})")
        
        print(f"\n--- MÉTRICAS DISCO SCAN ---")
        print(f"Movimientos totales del cabezal: {movimientos_total}")
        print(f"Promedio por operación: {movimientos_total/len(pistas_procesos):.2f}")
        print(f"Dirección inicial: {direccion_inicial}")
        
        return {
            'algoritmo': 'SCAN Disco',
            'movimientos_total': movimientos_total,
            'movimiento_promedio': movimientos_total / len(pistas_procesos) if pistas_procesos else 0,
            'tiempo_acceso_promedio': movimientos_total * 0.1,
            'orden_ejecucion': orden_ejecucion
        }