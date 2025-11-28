import random

class Proceso:
    def __init__(self, pid, tiempo_llegada):
        self.pid = pid  # ID del proceso
        self.tiempo_llegada = tiempo_llegada  # Cuándo llega el proceso
        self.tiempo_ejecucion = random.randint(1, 30)  # Tiempo que necesita para ejecutarse
        self.memoria_requerida = random.randint(4, 128)  # Memoria que necesita (MB)
        self.operaciones_disco = random.randint(0, 8)  # Operaciones de disco
        self.prioridad = random.randint(1, 5)  # Prioridad (1-5)
        
        # Atributos adicionales para análisis
        self.tipo_proceso = random.choice(['CPU_intensivo', 'IO_intensivo', 'mixto'])
        self.tiempo_espera = 0
        self.tiempo_finalizacion = 0
        self.archivos_accedidos = random.randint(0, 10)
        self.operaciones_red = random.randint(0, 3)
        
    def __str__(self):
        return f"Proceso {self.pid}: Llegada={self.tiempo_llegada}, Ejecución={self.tiempo_ejecucion}, Memoria={self.memoria_requerida}MB, Tipo={self.tipo_proceso}"
    
    
    
class GeneradorProcesos:
    """Clase para generar y gestionar procesos del sistema"""
    
    @staticmethod
    def generar_procesos(cantidad=1000):
        """Genera una mezcla de procesos para análisis completo"""
        procesos = []
        for i in range(cantidad):
            # Los procesos llegan en tiempos entre 0 y 1000 para mayor dispersión
            tiempo_llegada = random.randint(0, 1000)
            proceso = Proceso(i, tiempo_llegada)
            procesos.append(proceso)
        
        print(f"Generados {cantidad} procesos:")
        tipos = {'CPU_intensivo': 0, 'IO_intensivo': 0, 'mixto': 0}
        for p in procesos:
            tipos[p.tipo_proceso] += 1
        
        for tipo, count in tipos.items():
            print(f"  {tipo}: {count} ({count/cantidad*100:.1f}%)")
        
        return procesos
    
    @staticmethod
    def mostrar_procesos(procesos, limite=10):
        print(f"\n--- MOSTRANDO PRIMEROS {limite} PROCESOS ---")
        for i in range(min(limite, len(procesos))):
            print(procesos[i])
    
    @staticmethod
    def estadisticas_procesos(procesos):
        """Muestra estadísticas de los procesos generados"""
        if not procesos:
            return
        
        print(f"\n=== ESTADÍSTICAS DE {len(procesos)} PROCESOS ===")
        
        # Estadísticas de tiempo
        tiempos_ejecucion = [p.tiempo_ejecucion for p in procesos]
        print(f"Tiempo ejecución - Min: {min(tiempos_ejecucion)}, Max: {max(tiempos_ejecucion)}, Promedio: {sum(tiempos_ejecucion)/len(tiempos_ejecucion):.1f}")
        
        # Estadísticas de memoria
        memorias = [p.memoria_requerida for p in procesos]
        print(f"Memoria requerida - Min: {min(memorias)}MB, Max: {max(memorias)}MB, Promedio: {sum(memorias)/len(memorias):.1f}MB")
        
        # Estadísticas de disco
        discos = [p.operaciones_disco for p in procesos]
        print(f"Operaciones disco - Min: {min(discos)}, Max: {max(discos)}, Promedio: {sum(discos)/len(discos):.1f}")
        
        # Distribución por tipo
        tipos = {}
        for p in procesos:
            tipos[p.tipo_proceso] = tipos.get(p.tipo_proceso, 0) + 1
        
        print("\nDistribución por tipo:")
        for tipo, count in tipos.items():
            print(f"  {tipo}: {count} ({count/len(procesos)*100:.1f}%)")