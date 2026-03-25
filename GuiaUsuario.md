# 📚 Guía del Buscador DFS

## 🎮 ¿Cómo usar el programa?

### Pasos básicos:

1. **Ejecuta el programa**
python BuscadorDFS.py



2. **Ventana principal**
- Verás un laberinto de 8x8
- 🟩 **Verde** = Inicio (esquina arriba izquierda)
- 🟥 **Rojo** = Meta (esquina abajo derecha)
- ⬛ **Gris** = Pared (no se puede pasar)
- ⬜ **Blanco** = Camino libre

3. **Botones principales**
- **Nuevo** → Genera otro laberinto
- **Buscar** → El algoritmo empieza a explorar
- **Limpiar** → Borra la búsqueda actual

4. **Ajustes**
- **Tamaño**: Cambia el laberinto (5x5, 6x6, 7x7, 8x8, 10x10)
- **Velocidad**: Mueve la barra para ver más lento o rápido

5. **Interactividad**
- Puedes hacer clic en cualquier celda (excepto inicio/meta)
- Así puedes crear tu propio laberinto

### ¿Qué pasa cuando presionas "Buscar"?

1. Las celdas exploradas se ponen 🟨 **amarillas**
2. Cuando encuentra la meta, marca el camino en 🟦 **azul**
3. En la pestaña **"Resultados"** ves las estadísticas
4. En la pestaña **"Explicación"** ves cada paso

---

## 🎨 Significado de los colores

| Color | Significado |
|-------|-------------|
| 🟩 | **Inicio** - Donde empieza la búsqueda |
| 🟥 | **Meta** - Lugar al que queremos llegar |
| 🟨 | **Visitado** - Celdas que exploró el algoritmo |
| 🟦 | **Solución** - Camino final encontrado |
| ⬛ | **Pared** - No se puede pasar |
| ⬜ | **Camino** - Espacio libre (no explorado aún) |

---

## 🔍 ¿Qué es DFS? (Búsqueda en Profundidad)

Es un algoritmo que busca un camino **explorando hasta el final** antes de retroceder.

### Así funciona:

Piensa que estás en un laberinto real:

Empiezas en la entrada (🟩)

Caminas siempre derecho sin desviarte

Si llegas a un callejón sin salida, retrocedes

Pruebas otro camino

Repites hasta encontrar la salida (🟥)

### Ventajas:
- ✅ Usa poca memoria
- ✅ Fácil de entender
- ✅ Encuentra un camino (no siempre el más corto)

### Desventajas:
- ❌ No siempre encuentra el camino más rápido
- ❌ Puede dar vueltas si el laberinto es muy grande

---

## 📊 Estadísticas que te muestra

| Dato | ¿Qué significa? |
|------|-----------------|
| **Longitud** | Cuántos pasos dio para llegar a la meta |
| **Nodos visitados** | Cuántas celdas exploró |
| **Tiempo** | Cuánto tardó en milisegundos |
| **Eficiencia** | Qué tan cerca estuvo del camino ideal |

### Ejemplo de resultados:
✅ RUTA ENCONTRADA!
📏 Longitud: 15 pasos
⏱️ Tiempo: 120.50 ms
📊 Nodos visitados: 43

## 🛠️ Tecnologías usadas

- **Python 3** - Lenguaje de programación
- **Tkinter** - Para crear la ventana y los botones

*No necesitas instalar nada adicional, Python ya trae Tkinter.*

---

## 🤝 ¿Quieres mejorar el programa?

Puedes hacerlo tú mismo:

1. Cambia el tamaño del laberinto
2. Ajusta la velocidad
3. Modifica las paredes haciendo clic
4. Prueba diferentes caminos

### Ideas para mejorar:
- Añadir otros algoritmos (BFS, A*)
- Guardar laberintos favoritos
- Exportar resultados a un archivo

---

## 👨‍💻 Sobre el autor

Creado como proyecto para la materia de **Inteligencia Artificial**.

---

## 🙏 Agradecimientos

- A mis profesores por enseñarme algoritmos de búsqueda
- A mis compañeros que probaron el programa
- A la comunidad de Python por las herramientas

---

*¿Dudas? ¡Pruébalo tú mismo! Es la mejor forma de aprender.*