# 🖥️ Simulador de Sistemas Operativos - UMSA

## 📋 Descripción
Simulador completo de algoritmos de sistemas operativos desarrollado para la materia **Sistemas Operativos INF135** de la Universidad Mayor de San Andrés (UMSA). 

Implementa y compara algoritmos de:
- **Planificación de CPU** (FCFS, SJF, Round Robin)
- **Gestión de Memoria** (Particiones Fijas, Variables, Paginación)  
- **Planificación de Disco** (FCFS, SSTF, SCAN)

## 🚀 Características Principales

✅ **Más de 1000 procesos** para análisis robusto  
✅ **9 algoritmos diferentes** (3 por recurso)  
✅ **Interfaz gráfica** con visualizaciones  
✅ **Sistema de pruebas automatizadas**  
✅ **Métricas detalladas** de rendimiento  
✅ **Documentación completa**  

## 📁 Estructura del Proyecto

```
Proyecto_SO/
├── main.py                 # 🎯 Programa principal (consola)
├── interfaz_grafica.py     # 🖼️ Interfaz gráfica con matplotlib
├── procesos.py            # 🔄 Generación y gestión de procesos
├── algoritmos.py          # ⚙️ Implementación de todos los algoritmos
├── pruebas_sistema.py     # 🧪 Sistema de pruebas automatizadas
├── DOCUMENTACION.md       # 📚 Documentación técnica completa
├── README.md              # 📖 Este archivo
└── requirements.txt       # 📦 Dependencias del proyecto
```

## 🛠️ Instalación y Uso

### Prerrequisitos
- Python 3.8 o superior
- matplotlib (para gráficos)

### Instalación
```bash
# Clonar o descargar el proyecto
cd Proyecto_SO

# Instalar dependencias
pip install -r requirements.txt
```

### Ejecución

#### Modo Consola (Análisis Completo)
```bash
python main.py
```

#### Modo Interfaz Gráfica
```bash
python interfaz_grafica.py
```

#### Sistema de Pruebas
```bash
python pruebas_sistema.py
```

## 📊 Algoritmos Implementados

### 🖥️ CPU (Procesador)
| Algoritmo | Descripción | Métrica Principal |
|-----------|-------------|-------------------|
| **FCFS** | First-Come, First-Served | Tiempo de espera |
| **SJF** | Shortest Job First | Tiempo de espera |
| **Round Robin** | Quantum de tiempo | Tiempo de respuesta |

### 💾 Memoria Principal
| Algoritmo | Descripción | Métrica Principal |
|-----------|-------------|-------------------|
| **Particiones Fijas** | Tamaño fijo de partición | Tasa de admisión |
| **Particiones Variables** | Asignación dinámica | Utilización |
| **Paginación** | Marcos de página | Fallos de página |

### 💿 Disco (Memoria Secundaria)
| Algoritmo | Descripción | Métrica Principal |
|-----------|-------------|-------------------|
| **FCFS Disco** | Orden de llegada | Movimientos totales |
| **SSTF** | Shortest Seek Time First | Movimientos promedio |
| **SCAN** | Algoritmo del Ascensor | Eficiencia general |

## 📈 Métricas Evaluadas

### CPU
- ⏱️ Tiempo de espera promedio
- 🔄 Tiempo de respuesta promedio  
- 📊 Throughput (procesos/ut)
- 💯 Utilización de CPU (%)

### Memoria
- ✅ Tasa de admisión (%)
- 📊 Utilización de memoria (%)
- 🔧 Fragmentación interna/externa
- ❌ Fallos de página

### Disco
- 🔄 Movimientos totales del cabezal
- 📊 Movimiento promedio por operación
- ⏱️ Tiempo de acceso promedio

## 🎯 Casos de Uso

### Para Estudiantes
- Entender algoritmos de SO visualmente
- Comparar rendimiento entre algoritmos
- Realizar experimentos con diferentes parámetros

### Para Docentes
- Demostrar conceptos teóricos
- Generar datos para análisis
- Evaluar comprensión de algoritmos

### Para Investigación
- Analizar escalabilidad de algoritmos
- Probar nuevas configuraciones
- Generar reportes automáticos

## 🔧 Configuración

### Parámetros Modificables

```python
# En main.py
procesos = GeneradorProcesos.generar_procesos(1000)  # Cantidad de procesos

# En algoritmos.py
quantum = 4                    # Quantum para Round Robin
tamano_particion = 64         # Tamaño partición fija (MB)
memoria_total = 1024          # Memoria total sistema (MB)
marcos_disponibles = 256      # Marcos para paginación
```

## 📋 Ejemplo de Salida

```
🖥️  PROCESADOR:
   FCFS:       Espera=45.23, Throughput=0.892
   SJF:        Espera=32.15, Throughput=0.945
   Round Robin: Espera=38.67, Throughput=0.923

💾 MEMORIA:
   Fija:       Admisión=78.5%, Utilización=65.2%
   Variable:   Admisión=89.3%, Utilización=87.1%
   Paginación: Admisión=95.2%, Fallos=1247

💿 DISCO:
   FCFS: Movimientos=15420, Promedio=15.4
   SSTF: Movimientos=8930, Promedio=8.9
   SCAN: Movimientos=9240, Promedio=9.2

🏆 RECOMENDACIONES:
   Mejor CPU: SJF (menor tiempo de espera)
   Mejor Disco: SSTF (menos movimientos)
   Mejor Memoria: Paginación (mayor flexibilidad)
```

## 🧪 Sistema de Pruebas

El proyecto incluye un sistema automatizado de pruebas que:

- ✅ Valida el funcionamiento de todos los algoritmos
- 📊 Analiza escalabilidad con diferentes tamaños (100-2000 procesos)
- 💾 Guarda resultados en formato JSON
- 🔍 Realiza pruebas de validación entrada→salida

## 📚 Documentación Adicional

- **DOCUMENTACION.md**: Documentación técnica completa
- Comentarios en código para cada algoritmo
- Ejemplos de uso en cada módulo

## 🤝 Contribuciones

Este proyecto fue desarrollado como trabajo académico para INF135. 
Sugerencias y mejoras son bienvenidas.

## 📄 Licencia

Proyecto académico - Universidad Mayor de San Andrés (UMSA)  
Sistemas Operativos INF135 - Octubre 2025

---

## 🎓 Información Académica

**Universidad:** Universidad Mayor de San Andrés (UMSA)  
**Facultad:** Ciencias Puras y Naturales  
**Carrera:** Informática  
**Materia:** Sistemas Operativos INF135  
**Semestre:** II/2025  

---

*Desarrollado con 💻 y ☕ para el aprendizaje de Sistemas Operativos*