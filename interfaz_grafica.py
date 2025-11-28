import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.font_manager as fm
from procesos import GeneradorProcesos
from algoritmos import PlanificadorCPU, GestorMemoria, PlanificadorDisco

# Configurar estilo de matplotlib
plt.style.use('seaborn-v0_8')
plt.rcParams['font.size'] = 10

class InterfazMejorada:
    def __init__(self, root):
        self.root = root
        self.root.title("📊 Simulador de Sistemas Operativos - UMSA")
        self.root.geometry("1400x800")
        self.root.configure(bg='#f0f0f0')
        self.procesos = []
        self.resultados = {}
        
        self.crear_interfaz()
    
    def crear_interfaz(self):
        # Frame principal con pestañas
        notebook = ttk.Notebook(self.root)
        notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Pestaña 1: Simulación
        self.tab_simulacion = ttk.Frame(notebook, padding="10")
        notebook.add(self.tab_simulacion, text="🚀 Simulación")
        
        # Pestaña 2: Gráficos
        self.tab_graficos = ttk.Frame(notebook, padding="10")
        notebook.add(self.tab_graficos, text="📊 Gráficos")
        
        # Pestaña 3: Procesos
        self.tab_procesos = ttk.Frame(notebook, padding="10")
        notebook.add(self.tab_procesos, text="📋 Procesos")
        
        self.crear_tab_simulacion()
        self.crear_tab_graficos()
        self.crear_tab_procesos()
    
    def crear_tab_simulacion(self):
        # Frame superior - Configuración
        config_frame = ttk.LabelFrame(self.tab_simulacion, text="⚙️ Configuración", padding="15")
        config_frame.pack(fill=tk.X, pady=(0, 10))
        
        # Fila 1
        row1 = ttk.Frame(config_frame)
        row1.pack(fill=tk.X, pady=5)
        
        ttk.Label(row1, text="Número de procesos:", font=('Arial', 10, 'bold')).pack(side=tk.LEFT, padx=(0, 10))
        self.num_procesos = tk.StringVar(value="100")
        ttk.Entry(row1, textvariable=self.num_procesos, width=10, font=('Arial', 10)).pack(side=tk.LEFT, padx=(0, 30))
        
        ttk.Button(row1, text="🔄 Generar Procesos", 
                  command=self.generar_procesos, style='Accent.TButton').pack(side=tk.LEFT, padx=(0, 10))
        
        ttk.Button(row1, text="🎯 Ejecutar Todo", 
                  command=self.ejecutar_todo, style='Accent.TButton').pack(side=tk.LEFT, padx=(0, 10))
        
        ttk.Button(row1, text="🧹 Limpiar Todo", 
                  command=self.limpiar_todo).pack(side=tk.LEFT)
        
        # Fila 2 - Algoritmos individuales
        row2 = ttk.Frame(config_frame)
        row2.pack(fill=tk.X, pady=10)
        
        ttk.Label(row2, text="Algoritmos Individuales:", font=('Arial', 10, 'bold')).pack(side=tk.LEFT, padx=(0, 15))
        
        algorithms = [
            ("⏰ FCFS CPU", "FCFS"),
            ("⚡ SJF CPU", "SJF"), 
            ("💾 Memoria Fija", "MEM_FIJA"),
            ("🔄 Memoria Variable", "MEM_VAR"),
            ("📀 FCFS Disco", "DISCO_FCFS"),
            ("🎯 SSTF Disco", "DISCO_SSTF")
        ]
        
        for text, algo in algorithms:
            ttk.Button(row2, text=text, 
                      command=lambda a=algo: self.ejecutar_algoritmo(a)).pack(side=tk.LEFT, padx=5)
        
        # Frame inferior - Resultados
        resultados_frame = ttk.LabelFrame(self.tab_simulacion, text="📈 Resultados en Tiempo Real", padding="10")
        resultados_frame.pack(fill=tk.BOTH, expand=True)
        
        self.texto_resultados = scrolledtext.ScrolledText(resultados_frame, width=80, height=20, font=('Consolas', 9))
        self.texto_resultados.pack(fill=tk.BOTH, expand=True)
    
    def crear_tab_graficos(self):
        # Frame para gráficos
        graficos_frame = ttk.Frame(self.tab_graficos)
        graficos_frame.pack(fill=tk.BOTH, expand=True)
        
        # Frame para controles
        controles_frame = ttk.Frame(graficos_frame)
        controles_frame.pack(fill=tk.X, pady=(0, 10))
        
        ttk.Button(controles_frame, text="🔄 Actualizar Gráficos", 
                  command=self.actualizar_graficos, style='Accent.TButton').pack(side=tk.LEFT, padx=(0, 10))
        
        ttk.Button(controles_frame, text="💾 Guardar Gráficos", 
                  command=self.guardar_graficos).pack(side=tk.LEFT)
        
        # Frame para los gráficos
        self.graficos_frame = ttk.Frame(graficos_frame)
        self.graficos_frame.pack(fill=tk.BOTH, expand=True)
        
        # Placeholder para gráficos
        self.figura, self.axs = plt.subplots(2, 2, figsize=(12, 8))
        self.figura.tight_layout(pad=5.0)
        
        self.canvas = FigureCanvasTkAgg(self.figura, self.graficos_frame)
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
        
        # Mostrar mensaje inicial
        for ax in self.axs.flat:
            ax.text(0.5, 0.5, 'Ejecuta la simulación\ny luego actualiza gráficos', 
                   transform=ax.transAxes, ha='center', va='center', fontsize=12, color='gray')
            ax.set_xticks([])
            ax.set_yticks([])
        
        self.canvas.draw()
    
    def crear_tab_procesos(self):
        procesos_frame = ttk.Frame(self.tab_procesos)
        procesos_frame.pack(fill=tk.BOTH, expand=True)
        
        # Treeview para procesos
        columns = ("ID", "Llegada", "Ejecución", "Memoria", "Disco", "Prioridad")
        self.tree = ttk.Treeview(procesos_frame, columns=columns, show="headings", height=20)
        
        # Configurar columnas
        column_widths = {"ID": 60, "Llegada": 80, "Ejecución": 80, "Memoria": 100, "Disco": 80, "Prioridad": 80}
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=column_widths.get(col, 100))
        
        # Scrollbars
        v_scrollbar = ttk.Scrollbar(procesos_frame, orient=tk.VERTICAL, command=self.tree.yview)
        h_scrollbar = ttk.Scrollbar(procesos_frame, orient=tk.HORIZONTAL, command=self.tree.xview)
        self.tree.configure(yscrollcommand=v_scrollbar.set, xscrollcommand=h_scrollbar.set)
        
        # Empaquetar
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        v_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        h_scrollbar.pack(side=tk.BOTTOM, fill=tk.X)
        
        # Contador de procesos
        self.contador_label = ttk.Label(self.tab_procesos, text="Total de procesos: 0", font=('Arial', 10, 'bold'))
        self.contador_label.pack(side=tk.BOTTOM, pady=5)
    
    def generar_procesos(self):
        try:
            cantidad = int(self.num_procesos.get())
            if cantidad <= 0:
                messagebox.showerror("Error", "El número de procesos debe ser mayor a 0")
                return
            
            self.procesos = GeneradorProcesos.generar_procesos(cantidad)
            
            # Limpiar treeview
            for item in self.tree.get_children():
                self.tree.delete(item)
            
            # Mostrar procesos en treeview
            for proceso in self.procesos[:200]:  # Mostrar máximo 200
                self.tree.insert("", tk.END, values=(
                    proceso.pid, 
                    proceso.tiempo_llegada, 
                    proceso.tiempo_ejecucion,
                    f"{proceso.memoria_requerida}MB",
                    proceso.operaciones_disco,
                    proceso.prioridad
                ))
            
            self.contador_label.config(text=f"Total de procesos: {len(self.procesos)}")
            self.mostrar_resultado(f"✅ Generados {cantidad} procesos correctamente\n")
            
        except ValueError:
            messagebox.showerror("Error", "Por favor ingrese un número válido")
    
    def ejecutar_todo(self):
        if not self.procesos:
            messagebox.showwarning("Advertencia", "Primero genere procesos")
            return
        
        self.mostrar_resultado("🎯 === EJECUTANDO TODOS LOS ALGORITMOS ===\n")
        
        try:
            self.resultados['fcfs'] = PlanificadorCPU.FCFS(self.procesos)
            self.mostrar_resultado("\n" + "═"*60 + "\n")
            
            self.resultados['sjf'] = PlanificadorCPU.SJF(self.procesos)
            self.mostrar_resultado("\n" + "═"*60 + "\n")
            
            self.resultados['mem_fija'] = GestorMemoria.particiones_fijas(self.procesos)
            self.mostrar_resultado("\n" + "═"*60 + "\n")
            
            self.resultados['mem_var'] = GestorMemoria.particiones_variables(self.procesos)
            self.mostrar_resultado("\n" + "═"*60 + "\n")
            
            self.resultados['disco_fcfs'] = PlanificadorDisco.FCFS_disco(self.procesos)
            self.mostrar_resultado("\n" + "═"*60 + "\n")
            
            self.resultados['disco_sstf'] = PlanificadorDisco.SSTF(self.procesos)
            
            # Mostrar comparación final
            self.mostrar_comparacion()
            
            # Actualizar pestaña de gráficos
            self.root.after(100, self.actualizar_graficos)
            
        except Exception as e:
            messagebox.showerror("Error", f"Error en ejecución: {str(e)}")
    
    def ejecutar_algoritmo(self, algoritmo):
        if not self.procesos:
            messagebox.showwarning("Advertencia", "Primero genere procesos")
            return
        
        try:
            if algoritmo == "FCFS":
                self.mostrar_resultado("⏰ === ALGORITMO FCFS CPU ===\n")
                self.resultados['fcfs'] = PlanificadorCPU.FCFS(self.procesos)
            elif algoritmo == "SJF":
                self.mostrar_resultado("⚡ === ALGORITMO SJF CPU ===\n")
                self.resultados['sjf'] = PlanificadorCPU.SJF(self.procesos)
            elif algoritmo == "MEM_FIJA":
                self.mostrar_resultado("💾 === MEMORIA - PARTICIONES FIJAS ===\n")
                self.resultados['mem_fija'] = GestorMemoria.particiones_fijas(self.procesos)
            elif algoritmo == "MEM_VAR":
                self.mostrar_resultado("🔄 === MEMORIA - PARTICIONES VARIABLES ===\n")
                self.resultados['mem_var'] = GestorMemoria.particiones_variables(self.procesos)
            elif algoritmo == "DISCO_FCFS":
                self.mostrar_resultado("📀 === DISCO - FCFS ===\n")
                self.resultados['disco_fcfs'] = PlanificadorDisco.FCFS_disco(self.procesos)
            elif algoritmo == "DISCO_SSTF":
                self.mostrar_resultado("🎯 === DISCO - SSTF ===\n")
                self.resultados['disco_sstf'] = PlanificadorDisco.SSTF(self.procesos)
                
            self.mostrar_resultado("\n" + "═"*60 + "\n")
            self.root.after(100, self.actualizar_graficos)
            
        except Exception as e:
            messagebox.showerror("Error", f"Error en {algoritmo}: {str(e)}")
    
    def actualizar_graficos(self):
        if not self.resultados:
            return
        
        # Limpiar gráficos
        for ax in self.axs.flat:
            ax.clear()
        
        # Gráfico 1: Comparación de CPU
        if 'fcfs' in self.resultados and 'sjf' in self.resultados:
            algoritmos_cpu = ['FCFS', 'SJF']
            tiempos_espera = [
                self.resultados['fcfs']['tiempo_espera_promedio'],
                self.resultados['sjf']['tiempo_espera_promedio']
            ]
            
            bars = self.axs[0,0].bar(algoritmos_cpu, tiempos_espera, color=['#3498db', '#e74c3c'], alpha=0.8)
            self.axs[0,0].set_title('⏰ Comparación de Algoritmos CPU\n(Tiempo Espera Promedio)', fontweight='bold')
            self.axs[0,0].set_ylabel('Tiempo de Espera')
            
            # Añadir valores en las barras
            for bar, valor in zip(bars, tiempos_espera):
                self.axs[0,0].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.1, 
                                  f'{valor:.1f}', ha='center', va='bottom', fontweight='bold')
        
        # Gráfico 2: Eficiencia de Memoria
        if 'mem_fija' in self.resultados and 'mem_var' in self.resultados:
            algoritmos_mem = ['Part. Fijas', 'Part. Variables']
            utilizacion = [
                self.resultados['mem_fija']['utilizacion_memoria'],
                self.resultados['mem_var']['utilizacion_memoria']
            ]
            
            bars = self.axs[0,1].bar(algoritmos_mem, utilizacion, color=['#2ecc71', '#f39c12'], alpha=0.8)
            self.axs[0,1].set_title('💾 Utilización de Memoria\n(Porcentaje)', fontweight='bold')
            self.axs[0,1].set_ylabel('Porcentaje (%)')
            self.axs[0,1].set_ylim(0, 100)
            
            for bar, valor in zip(bars, utilizacion):
                self.axs[0,1].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1, 
                                  f'{valor:.1f}%', ha='center', va='bottom', fontweight='bold')
        
        # Gráfico 3: Desempeño de Disco
        if 'disco_fcfs' in self.resultados and 'disco_sstf' in self.resultados:
            algoritmos_disco = ['FCFS', 'SSTF']
            movimientos = [
                self.resultados['disco_fcfs']['movimientos_total'],
                self.resultados['disco_sstf']['movimientos_total']
            ]
            
            bars = self.axs[1,0].bar(algoritmos_disco, movimientos, color=['#9b59b6', '#1abc9c'], alpha=0.8)
            self.axs[1,0].set_title('📀 Movimientos de Cabezal de Disco\n(Total)', fontweight='bold')
            self.axs[1,0].set_ylabel('Movimientos')
            
            for bar, valor in zip(bars, movimientos):
                self.axs[1,0].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 10, 
                                  f'{valor}', ha='center', va='bottom', fontweight='bold')
        
        # Gráfico 4: Tasa de Admisión
        if 'mem_fija' in self.resultados and 'mem_var' in self.resultados:
            algoritmos_mem = ['Part. Fijas', 'Part. Variables']
            admision = [
                self.resultados['mem_fija']['tasa_admision'],
                self.resultados['mem_var']['tasa_admision']
            ]
            
            bars = self.axs[1,1].bar(algoritmos_mem, admision, color=['#e67e22', '#34495e'], alpha=0.8)
            self.axs[1,1].set_title('📊 Tasa de Admisión de Procesos\n(Porcentaje)', fontweight='bold')
            self.axs[1,1].set_ylabel('Porcentaje (%)')
            self.axs[1,1].set_ylim(0, 100)
            
            for bar, valor in zip(bars, admision):
                self.axs[1,1].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1, 
                                  f'{valor:.1f}%', ha='center', va='bottom', fontweight='bold')
        
        # Ajustar layout
        self.figura.tight_layout(pad=3.0)
        self.canvas.draw()
    
    def guardar_graficos(self):
        try:
            self.figura.savefig('resultados_simulacion.png', dpi=300, bbox_inches='tight')
            messagebox.showinfo("Éxito", "📁 Gráficos guardados como 'resultados_simulacion.png'")
        except Exception as e:
            messagebox.showerror("Error", f"No se pudieron guardar los gráficos: {str(e)}")
    
    def mostrar_resultado(self, texto):
        self.texto_resultados.insert(tk.END, texto)
        self.texto_resultados.see(tk.END)
        self.root.update()
    
    def mostrar_comparacion(self):
        if not all(k in self.resultados for k in ['fcfs', 'sjf', 'mem_fija', 'mem_var', 'disco_fcfs', 'disco_sstf']):
            return
        
        comparacion = f"""
🏆 === COMPARACIÓN FINAL ===

⏰ CPU:
  FCFS  - Tiempo espera: {self.resultados['fcfs']['tiempo_espera_promedio']:.2f}
  SJF   - Tiempo espera: {self.resultados['sjf']['tiempo_espera_promedio']:.2f}

💾 Memoria:
  Fija     - Admisión: {self.resultados['mem_fija']['tasa_admision']:.1f}%, Utilización: {self.resultados['mem_fija']['utilizacion_memoria']:.1f}%
  Variable - Admisión: {self.resultados['mem_var']['tasa_admision']:.1f}%, Utilización: {self.resultados['mem_var']['utilizacion_memoria']:.1f}%

📀 Disco:
  FCFS - Movimientos: {self.resultados['disco_fcfs']['movimientos_total']}
  SSTF - Movimientos: {self.resultados['disco_sstf']['movimientos_total']} ({(1 - self.resultados['disco_sstf']['movimientos_total']/self.resultados['disco_fcfs']['movimientos_total'])*100:.1f}% mejor)

🎯 Recomendación: {'FCFS' if self.resultados['fcfs']['tiempo_espera_promedio'] < self.resultados['sjf']['tiempo_espera_promedio'] else 'SJF'} para CPU, SSTF para disco
"""
        
        self.mostrar_resultado(comparacion)
    
    def limpiar_todo(self):
        self.texto_resultados.delete(1.0, tk.END)
        for item in self.tree.get_children():
            self.tree.delete(item)
        self.procesos = []
        self.resultados = {}
        self.contador_label.config(text="Total de procesos: 0")
        
        # Limpiar gráficos
        for ax in self.axs.flat:
            ax.clear()
            ax.text(0.5, 0.5, 'Ejecuta la simulación\ny luego actualiza gráficos', 
                   transform=ax.transAxes, ha='center', va='center', fontsize=12, color='gray')
            ax.set_xticks([])
            ax.set_yticks([])
        self.canvas.draw()
        
        self.mostrar_resultado("🧹 Todo limpiado. Listo para nueva simulación.\n")

def main():
    root = tk.Tk()
    
    # Configurar estilo moderno
    style = ttk.Style()
    style.theme_use('clam')
    
    app = InterfazMejorada(root)
    root.mainloop()

if __name__ == "__main__":
    main()