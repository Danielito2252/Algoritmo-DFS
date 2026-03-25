# DFS_con_explicacion.py
import tkinter as tk
from tkinter import ttk, messagebox
import random
import time

class BuscadorDFS:
    def __init__(self):
        self.ventana = tk.Tk()
        self.ventana.title("🔍 Búsqueda en Profundidad (DFS) ")
        self.ventana.geometry("1300x800")
        
        # Configuración
        self.tamaño = 8
        self.celda = 50
        self.velocidad = 0.2
        self.camino_encontrado = []
        self.direcciones_usadas = []
        
        # Matriz del laberinto
        self.laberinto = []
        self.botones_celdas = []
        
        self.crear_interfaz()
        self.generar_laberinto()
        self.ventana.mainloop()
    
    def crear_interfaz(self):
        # Panel principal
        panel_principal = ttk.PanedWindow(self.ventana, orient=tk.HORIZONTAL)
        panel_principal.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Panel izquierdo - Laberinto
        panel_izq = ttk.Frame(panel_principal)
        panel_principal.add(panel_izq, weight=1)
        
        # Título
        titulo = tk.Label(
            panel_izq,
            text="🔍 LABERINTO INTERACTIVO",
            font=("Arial", 14, "bold"),
            bg='#2C3E50',
            fg='white',
            pady=10
        )
        titulo.pack(fill=tk.X)
        
        # Frame del laberinto
        laberinto_frame = ttk.LabelFrame(panel_izq, text="🗺️ Exploración", padding=10)
        laberinto_frame.pack(pady=10, padx=10, fill=tk.BOTH, expand=True)
        
        self.frame_laberinto = tk.Frame(laberinto_frame)
        self.frame_laberinto.pack()
        
        # Controles
        control_frame = ttk.Frame(laberinto_frame)
        control_frame.pack(fill=tk.X, pady=10)
        
        ttk.Button(
            control_frame,
            text="🎲 Nuevo",
            command=self.nuevo_laberinto,
            width=10
        ).pack(side=tk.LEFT, padx=2)
        
        ttk.Button(
            control_frame,
            text="▶️ Buscar",
            command=self.buscar_ruta,
            width=10
        ).pack(side=tk.LEFT, padx=2)
        
        ttk.Button(
            control_frame,
            text="⏹️ Limpiar",
            command=self.limpiar,
            width=10
        ).pack(side=tk.LEFT, padx=2)
        
        # Configuración
        config_frame = ttk.Frame(laberinto_frame)
        config_frame.pack(fill=tk.X, pady=5)
        
        ttk.Label(config_frame, text="Tamaño:").pack(side=tk.LEFT)
        self.tamaño_combo = ttk.Combobox(
            config_frame,
            values=['5', '6', '7', '8', '10'],
            width=5,
            state='readonly'
        )
        self.tamaño_combo.set('8')
        self.tamaño_combo.pack(side=tk.LEFT, padx=5)
        self.tamaño_combo.bind('<<ComboboxSelected>>', self.cambiar_tamaño)
        
        ttk.Label(config_frame, text="Velocidad:").pack(side=tk.LEFT, padx=(10,0))
        self.velocidad_scale = ttk.Scale(
            config_frame,
            from_=0,
            to=1,
            value=0.3,
            orient=tk.HORIZONTAL,
            length=100
        )
        self.velocidad_scale.pack(side=tk.LEFT, padx=5)
        
        # Leyenda
        leyenda_frame = tk.Frame(laberinto_frame, bg='#ECF0F1', relief=tk.GROOVE, bd=2)
        leyenda_frame.pack(fill=tk.X, pady=5)
        
        leyendas = [
            ('🟩', 'Inicio', '#27AE60'),
            ('🟥', 'Fin', '#E74C3C'),
            ('🟨', 'Visitado', '#F39C12'),
            ('🟦', 'Solución', '#3498DB'),
            ('⬛', 'Pared', '#2C3E50'),
            ('⬜', 'Camino', '#ECF0F1')
        ]
        
        for icono, texto, color in leyendas:
            lbl = tk.Label(
                leyenda_frame,
                text=f"{icono} {texto}",
                bg=color,
                fg='white' if color == '#2C3E50' else 'black',
                padx=10,
                pady=2
            )
            lbl.pack(side=tk.LEFT, padx=5, pady=5)
        
        # Panel derecho - Información y explicación
        panel_der = ttk.Frame(panel_principal)
        panel_principal.add(panel_der, weight=1)
        
        # Notebook para pestañas
        notebook = ttk.Notebook(panel_der)
        notebook.pack(fill=tk.BOTH, expand=True, pady=10, padx=10)
        
        # Pestaña 1: Resultados
        resultados_frame = ttk.Frame(notebook)
        notebook.add(resultados_frame, text="📊 Resultados")
        
        self.info_text = tk.Text(resultados_frame, height=15, font=('Courier', 10))
        self.info_text.pack(fill=tk.BOTH, expand=True)
        
        scroll1 = ttk.Scrollbar(self.info_text)
        scroll1.pack(side=tk.RIGHT, fill=tk.Y)
        self.info_text.config(yscrollcommand=scroll1.set)
        
        # Pestaña 2: Explicación paso a paso
        explicacion_frame = ttk.Frame(notebook)
        notebook.add(explicacion_frame, text="📝 Explicación")
        
        self.explicacion_text = tk.Text(explicacion_frame, height=20, font=('Arial', 11))
        self.explicacion_text.pack(fill=tk.BOTH, expand=True)
        
        scroll2 = ttk.Scrollbar(self.explicacion_text)
        scroll2.pack(side=tk.RIGHT, fill=tk.Y)
        self.explicacion_text.config(yscrollcommand=scroll2.set)
        
        # Pestaña 3: Estadísticas
        stats_frame = ttk.Frame(notebook)
        notebook.add(stats_frame, text="📈 Estadísticas")
        
        self.stats_text = tk.Text(stats_frame, height=15, font=('Courier', 11))
        self.stats_text.pack(fill=tk.BOTH, expand=True)
        
        # Botones adicionales
        btn_frame = ttk.Frame(panel_der)
        btn_frame.pack(fill=tk.X, pady=5)
        
        ttk.Button(
            btn_frame,
            text="📋 Generar Explicación",
            command=self.generar_explicacion,
            width=20
        ).pack(side=tk.LEFT, padx=2)
        
        ttk.Button(
            btn_frame,
            text="📊 Ver Estadísticas",
            command=self.mostrar_estadisticas,
            width=20
        ).pack(side=tk.LEFT, padx=2)
    
    def generar_laberinto(self):
        """Genera un laberinto aleatorio"""
        self.laberinto = []
        for i in range(self.tamaño):
            fila = []
            for j in range(self.tamaño):
                if random.random() < 0.3:
                    fila.append(1)
                else:
                    fila.append(0)
            self.laberinto.append(fila)
        
        self.laberinto[0][0] = 0
        self.laberinto[self.tamaño-1][self.tamaño-1] = 0
        
        self.actualizar_interfaz()
        self.camino_encontrado = []
        self.direcciones_usadas = []
    
    def actualizar_interfaz(self):
        """Actualiza la interfaz del laberinto"""
        for widget in self.frame_laberinto.winfo_children():
            widget.destroy()
        
        self.botones_celdas = []
        for i in range(self.tamaño):
            fila = []
            for j in range(self.tamaño):
                if (i, j) == (0, 0):
                    color = '#27AE60'
                    texto = "S"
                elif (i, j) == (self.tamaño-1, self.tamaño-1):
                    color = '#E74C3C'
                    texto = "E"
                elif self.laberinto[i][j] == 1:
                    color = '#2C3E50'
                    texto = ""
                else:
                    color = '#ECF0F1'
                    texto = ""
                
                btn = tk.Button(
                    self.frame_laberinto,
                    width=4,
                    height=2,
                    bg=color,
                    text=texto,
                    font=('Arial', 8, 'bold'),
                    relief=tk.RAISED,
                    command=lambda x=i, y=j: self.cambiar_celda(x, y)
                )
                btn.grid(row=i, column=j, padx=1, pady=1)
                fila.append(btn)
            self.botones_celdas.append(fila)
    
    def cambiar_celda(self, i, j):
        """Permite editar el laberinto"""
        if (i, j) not in [(0, 0), (self.tamaño-1, self.tamaño-1)]:
            self.laberinto[i][j] = 1 if self.laberinto[i][j] == 0 else 0
            self.actualizar_interfaz()
    
    def cambiar_tamaño(self, event=None):
        """Cambia el tamaño del laberinto"""
        nuevo = int(self.tamaño_combo.get())
        if nuevo != self.tamaño:
            self.tamaño = nuevo
            self.generar_laberinto()
    
    def obtener_direccion(self, pos1, pos2):
        """Determina la dirección entre dos posiciones"""
        i1, j1 = pos1
        i2, j2 = pos2
        
        if i2 < i1:
            return "↑ ARRIBA"
        elif i2 > i1:
            return "↓ ABAJO"
        elif j2 < j1:
            return "← IZQUIERDA"
        elif j2 > j1:
            return "→ DERECHA"
        return "?"
    
    def dfs(self, actual, visitados, camino, profundidad):
        """Algoritmo DFS recursivo"""
        i, j = actual
        
        visitados.add(actual)
        camino.append(actual)
        
        # Visualización
        if actual not in [(0, 0), (self.tamaño-1, self.tamaño-1)]:
            self.botones_celdas[i][j].config(bg='#F39C12')
            self.ventana.update()
            if self.velocidad > 0:
                time.sleep(self.velocidad)
        
        if actual == (self.tamaño-1, self.tamaño-1):
            self.camino_encontrado = camino.copy()
            return True
        
        # Explorar vecinos
        movimientos = [(-1, 0), (0, 1), (1, 0), (0, -1)]
        
        for di, dj in movimientos:
            ni, nj = i + di, j + dj
            
            if 0 <= ni < self.tamaño and 0 <= nj < self.tamaño:
                if self.laberinto[ni][nj] == 0 and (ni, nj) not in visitados:
                    if self.dfs((ni, nj), visitados, camino, profundidad + 1):
                        return True
        
        # Backtracking
        camino.pop()
        if actual not in [(0, 0), (self.tamaño-1, self.tamaño-1)]:
            self.botones_celdas[i][j].config(bg='#ECF0F1')
            self.ventana.update()
            if self.velocidad > 0:
                time.sleep(self.velocidad / 2)
        
        return False
    
    def buscar_ruta(self):
        """Inicia la búsqueda DFS"""
        self.limpiar()
        self.velocidad = self.velocidad_scale.get()
        
        self.info_text.delete(1.0, tk.END)
        self.info_text.insert(tk.END, "🔍 Buscando ruta...\n\n")
        self.ventana.update()
        
        # Iniciar DFS
        visitados = set()
        camino = []
        self.camino_encontrado = []
        
        inicio_tiempo = time.time()
        encontrado = self.dfs((0, 0), visitados, camino, 0)
        fin_tiempo = time.time()
        
        tiempo_ms = (fin_tiempo - inicio_tiempo) * 1000
        
        if encontrado:
            # Marcar camino solución
            for pos in self.camino_encontrado:
                if pos not in [(0, 0), (self.tamaño-1, self.tamaño-1)]:
                    x, y = pos
                    self.botones_celdas[x][y].config(bg='#3498DB')
            
            self.info_text.insert(tk.END, "✅ RUTA ENCONTRADA!\n")
            self.info_text.insert(tk.END, f"📏 Longitud: {len(self.camino_encontrado)} pasos\n")
            self.info_text.insert(tk.END, f"⏱️ Tiempo: {tiempo_ms:.2f} ms\n")
            self.info_text.insert(tk.END, f"📊 Nodos visitados: {len(visitados)}\n")
            
            # Mostrar el camino
            self.info_text.insert(tk.END, "\n📌 Camino:\n")
            for i, pos in enumerate(self.camino_encontrado):
                self.info_text.insert(tk.END, f"{i}: {pos}\n")
            
            # Generar explicación automáticamente
            self.generar_explicacion()
            
        else:
            self.info_text.insert(tk.END, "❌ No se encontró ruta\n")
            self.info_text.insert(tk.END, f"📊 Nodos visitados: {len(visitados)}\n")
            messagebox.showwarning("❌ Sin solución", "No hay camino al destino")
    
    def generar_explicacion(self):
        """Genera una explicación detallada del camino encontrado"""
        if not self.camino_encontrado:
            self.explicacion_text.delete(1.0, tk.END)
            self.explicacion_text.insert(tk.END, "❌ No hay camino para explicar.\n")
            self.explicacion_text.insert(tk.END, "Primero busca una ruta con el botón 'Buscar'.")
            return
        
        self.explicacion_text.delete(1.0, tk.END)
        
        explicacion = f"""
{'='*60}
🔍 EXPLICACIÓN DETALLADA DEL CAMINO ENCONTRADO
{'='*60}

📌 CAMINO RECORRIDO (paso a paso):
{'─'*60}
"""
        
        # Contadores para estadísticas
        movimientos = {'→ DERECHA': 0, '← IZQUIERDA': 0, '↓ ABAJO': 0, '↑ ARRIBA': 0}
        
        for i in range(len(self.camino_encontrado) - 1):
            pos_actual = self.camino_encontrado[i]
            pos_siguiente = self.camino_encontrado[i + 1]
            
            direccion = self.obtener_direccion(pos_actual, pos_siguiente)
            movimientos[direccion] += 1
            
            explicacion += f"""
Paso {i}: {pos_actual} → {pos_siguiente}
   • Dirección: {direccion}
   • Movimiento: {'Hacia la derecha' if 'DERECHA' in direccion else 
                  'Hacia la izquierda' if 'IZQUIERDA' in direccion else
                  'Hacia abajo' if 'ABAJO' in direccion else
                  'Hacia arriba'}
"""
        
        explicacion += f"""
{'─'*60}
📍 Punto de inicio: {self.camino_encontrado[0]} (🟩)
📍 Punto final: {self.camino_encontrado[-1]} (🟥)
📏 Total de pasos: {len(self.camino_encontrado) - 1}

{'='*60}
📊 ANÁLISIS DE MOVIMIENTOS:
{'─'*60}
• → Derecha:  {movimientos['→ DERECHA']} veces
• ↓ Abajo:    {movimientos['↓ ABAJO']} veces
• ← Izquierda: {movimientos['← IZQUIERDA']} veces
• ↑ Arriba:   {movimientos['↑ ARRIBA']} veces

🎯 TOTAL: {len(self.camino_encontrado) - 1} movimientos

{'='*60}
💡 EXPLICACIÓN DEL ALGORITMO:
{'─'*60}
El algoritmo DFS (Búsqueda en Profundidad) encontró este camino:

1️⃣ Comenzó en la esquina superior izquierda (0,0)
2️⃣ Intentó moverse en este orden: ARRIBA → DERECHA → ABAJO → IZQUIERDA
3️⃣ Cuando encontró una pared, retrocedió (backtracking)
4️⃣ Continuó hasta encontrar la salida en ({self.tamaño-1}, {self.tamaño-1})

📝 CARACTERÍSTICAS DE ESTE CAMINO:
• {'Es un camino eficiente' if len(self.camino_encontrado) <= self.tamaño*1.5 else 'No es el camino más corto'}
• {'Tuvo que rodear paredes' if movimientos['← IZQUIERDA'] > 0 or movimientos['↑ ARRIBA'] > 0 else 'Fue en línea recta'}
• Exploró profundamente antes de retroceder

{'='*60}
"""
        
        self.explicacion_text.insert(tk.END, explicacion)
        self.mostrar_estadisticas()
    
    def mostrar_estadisticas(self):
        """Muestra estadísticas detalladas"""
        self.stats_text.delete(1.0, tk.END)
        
        if not self.camino_encontrado:
            self.stats_text.insert(tk.END, "No hay datos estadísticos disponibles.")
            return
        
        # Calcular métricas
        total_celdas = self.tamaño * self.tamaño
        paredes = sum(fila.count(1) for fila in self.laberinto)
        caminos_libres = total_celdas - paredes
        
        # Longitud óptima (Manhattan)
        longitud_optima = (self.tamaño - 1) * 2
        eficiencia = (longitud_optima / (len(self.camino_encontrado) - 1)) * 100 if len(self.camino_encontrado) > 1 else 0
        
        stats = f"""
{'='*50}
📈 ESTADÍSTICAS COMPLETAS
{'='*50}

🗺️ INFORMACIÓN DEL LABERINTO:
• Tamaño: {self.tamaño} x {self.tamaño}
• Celdas totales: {total_celdas}
• Paredes: {paredes} ({paredes*100//total_celdas}%)
• Caminos libres: {caminos_libres}

🎯 INFORMACIÓN DE LA RUTA:
• Longitud encontrada: {len(self.camino_encontrado) - 1} pasos
• Longitud óptima: {longitud_optima} pasos
• Eficiencia: {eficiencia:.1f}%
• Diferencia con óptimo: {len(self.camino_encontrado) - 1 - longitud_optima} pasos extra

📊 CALIFICACIÓN DEL ALGORITMO:
• {'⭐ EXCELENTE' if eficiencia > 90 else 
   '👍 BUENO' if eficiencia > 70 else
   '⚠️ REGULAR' if eficiencia > 50 else
   '❌ MALO'}

🧠 ANÁLISIS DE COMPLEJIDAD:
• Tiempo de ejecución: O(V + E) donde V = {total_celdas}
• Memoria utilizada: O(h) donde h = profundidad máxima
• Backtracking: {'Mucho' if eficiencia < 50 else 'Poco'}

{'='*50}
"""
        self.stats_text.insert(tk.END, stats)
    
    def limpiar(self):
        """Limpia la búsqueda actual"""
        self.actualizar_interfaz()
        self.info_text.delete(1.0, tk.END)
        self.explicacion_text.delete(1.0, tk.END)
        self.stats_text.delete(1.0, tk.END)
        self.camino_encontrado = []
    
    def nuevo_laberinto(self):
        """Genera nuevo laberinto"""
        self.generar_laberinto()
        self.limpiar()
        self.info_text.insert(tk.END, "🎲 Nuevo laberinto generado\n")


# ===== PROGRAMA PRINCIPAL =====
if __name__ == "__main__":
    print("=" * 50)
    print("🚀 Buscador DFS - Con Explicación Paso a Paso")
    print("=" * 50)
    print("\n✅ NUEVAS CARACTERÍSTICAS:")
    print("• Explicación detallada del camino")
    print("• Estadísticas completas")
    print("• Análisis de movimientos")
    print("• Eficiencia del algoritmo")
    print("\n🎮 Cómo usar:")
    print("1. Haz clic en 'Buscar'")
    print("2. Ve a la pestaña 'Explicación'")
    print("3. Ve a la pestaña 'Estadísticas'")
    print("\n" + "=" * 50)
    
    app = BuscadorDFS()