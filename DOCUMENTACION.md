# SIMULADOR DE SISTEMAS OPERATIVOS - UMSA
## Trabajo de Semestre - Sistemas Operativos INF135

### IDENTIFICACIÓN DEL PROYECTO

**Estudiante:** [Tu Nombre]  
**Materia:** Sistemas Operativos INF135  
**Fecha:** Octubre 2025  
**Universidad:** Universidad Mayor de San Andrés (UMSA)

---

## 1. RECURSOS Y ALGORITMOS DESARROLLADOS

### 🖥️ PROCESADOR (CPU)
1. **FCFS (First-Come, First-Served)**
2. **SJF (Shortest Job First)**
3. **Round Robin** con quantum configurable

### 💾 MEMORIA PRINCIPAL
1. **Particiones Fijas** con tamaño fijo de partición
2. **Particiones Variables** con asignación dinámica
3. **Paginación** con marcos de página configurables

### 💿 MEMORIA SECUNDARIA (DISCO)
1. **FCFS Disco** - Orden de llegada
2. **SSTF (Shortest Seek Time First)** - Tiempo de búsqueda más corto
3. **SCAN (Algoritmo del Ascensor)** - Movimiento unidireccional

---

## 2. PROBLEMA DEFINIDO

### Descripción del Problema
El sistema operativo debe gestionar eficientemente múltiples recursos simultáneamente:
- **Planificación de CPU** para 1000+ procesos concurrentes
- **Gestión de memoria** con diferentes estrategias de asignación
- **Planificación de disco** para minimizar tiempos de acceso

### Objetivos Específicos
1. **Analizar el rendimiento** de diferentes algoritmos de planificación
2. **Comparar métricas** de eficiencia entre algoritmos
3. **Identificar el mejor algoritmo** para cada recurso según las condiciones
4. **Simular un entorno real** con procesos heterogéneos

### Qué Resolver
- **Tiempo de espera promedio** en planificación de CPU
- **Utilización de memoria** y fragmentación
- **Movimientos de cabezal** en acceso a disco
- **Throughput del sistema** y eficiencia general

---

## 3. ESTRATEGIA DE SOLUCIÓN

### Cómo se Resuelve

#### Fase 1: Generación de Procesos
```python
# Generar 1000+ procesos con características aleatorias
procesos = GeneradorProcesos.generar_procesos(1000)
```
- Procesos con diferentes tipos: CPU_intensivo, IO_intensivo, mixto
- Tiempos de llegada distribuidos entre 0-1000
- Memoria requerida: 4-128 MB
- Operaciones de disco: 0-8 por proceso

#### Fase 2: Aplicación de Algoritmos
```python
# CPU
resultado_fcfs = PlanificadorCPU.FCFS(procesos)
resultado_sjf = PlanificadorCPU.SJF(procesos)
resultado_rr = PlanificadorCPU.RoundRobin(procesos)

# Memoria
memoria_fija = GestorMemoria.particiones_fijas(procesos)
memoria_variable = GestorMemoria.particiones_variables(procesos)
memoria_paginacion = GestorMemoria.paginacion(procesos)

# Disco
disco_fcfs = PlanificadorDisco.FCFS_disco(procesos)
disco_sstf = PlanificadorDisco.SSTF(procesos)
disco_scan = PlanificadorDisco.SCAN(procesos)
```

#### Fase 3: Análisis y Comparación
- Recolección de métricas de rendimiento
- Comparación estadística entre algoritmos
- Generación de recomendaciones

---

## 4. DISEÑO DE LA ESTRATEGIA GENERAL

### Arquitectura del Sistema

```
┌─────────────────────────────────────────────────────────────┐
│                    SIMULADOR SO - UMSA                     │
├─────────────────────────────────────────────────────────────┤
│  main.py           │  Controlador principal y comparación  │
│  procesos.py       │  Generación y gestión de procesos     │
│  algoritmos.py     │  Implementación de algoritmos         │
│  interfaz_grafica.py│  GUI con visualización y gráficos    │
└─────────────────────────────────────────────────────────────┘
```

### Flujo de Ejecución

1. **Inicialización**
   - Configuración de parámetros
   - Generación de procesos

2. **Ejecución de Algoritmos**
   - Procesador: FCFS → SJF → Round Robin
   - Memoria: Fijas → Variables → Paginación
   - Disco: FCFS → SSTF → SCAN

3. **Recolección de Métricas**
   - Tiempo de espera promedio
   - Throughput del sistema
   - Utilización de recursos
   - Fragmentación de memoria

4. **Análisis Comparativo**
   - Identificación del mejor algoritmo por recurso
   - Generación de recomendaciones
   - Visualización de resultados

---

## 5. MÉTRICAS EVALUADAS

### 🖥️ Métricas de CPU
- **Tiempo de espera promedio**
- **Tiempo de respuesta promedio**
- **Throughput** (procesos/unidad de tiempo)
- **Utilización de CPU** (%)

### 💾 Métricas de Memoria
- **Tasa de admisión** (% procesos admitidos)
- **Utilización de memoria** (%)
- **Fragmentación interna/externa**
- **Fallos de página** (para paginación)

### 💿 Métricas de Disco
- **Movimientos totales del cabezal**
- **Movimiento promedio por operación**
- **Tiempo de acceso promedio**

---

## 6. RESULTADOS ESPERADOS

### Hipótesis de Rendimiento

#### CPU
- **SJF**: Menor tiempo de espera promedio
- **Round Robin**: Mejor para sistemas interactivos
- **FCFS**: Más simple pero menos eficiente

#### Memoria
- **Paginación**: Mayor flexibilidad y utilización
- **Particiones Variables**: Mejor que fijas en utilización
- **Particiones Fijas**: Más simple pero con fragmentación interna

#### Disco
- **SCAN**: Mejor rendimiento general
- **SSTF**: Menor movimiento pero posible inanición
- **FCFS**: Justo pero ineficiente

---

## 7. INSTRUCCIONES DE USO

### Ejecución por Consola
```bash
python main.py
```

### Ejecución con Interfaz Gráfica
```bash
python interfaz_grafica.py
```

### Configuración de Parámetros
- **Número de procesos**: Modificar en `main.py` línea 6
- **Quantum Round Robin**: Modificar en `algoritmos.py` línea 95
- **Tamaño de partición**: Modificar en `algoritmos.py` línea 120
- **Marcos de página**: Modificar en `algoritmos.py` línea 180

---

## 8. ESTRUCTURA DE ARCHIVOS

```
Proyecto_SO/
├── main.py                 # Programa principal
├── procesos.py            # Generación de procesos
├── algoritmos.py          # Implementación de algoritmos
├── interfaz_grafica.py    # GUI con matplotlib
├── DOCUMENTACION.md       # Este archivo
├── requirements.txt       # Dependencias (crear si es necesario)
└── resultados_simulacion.png  # Gráficos generados
```

---

## 9. DEPENDENCIAS

```python
# Librerías estándar de Python
import random
import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox

# Librerías para gráficos
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
```

---

## 10. CONCLUSIONES ESPERADAS

Al finalizar la ejecución, el sistema proporcionará:

1. **Análisis comparativo** de todos los algoritmos implementados
2. **Recomendaciones** sobre qué algoritmo usar en cada escenario
3. **Métricas detalladas** de rendimiento para cada recurso
4. **Visualizaciones gráficas** de los resultados obtenidos

El proyecto demuestra la aplicación práctica de algoritmos de sistemas operativos en un entorno controlado con más de 1000 procesos, cumpliendo con los requisitos académicos establecidos.