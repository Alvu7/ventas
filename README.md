# Laboratorio Estructura de Datos II - Rutas Aéreas

Proyecto original en Python para analizar rutas aéreas con un **grafo simple, no dirigido y ponderado** a partir del archivo `flights_final.csv`.

## Objetivo académico

Este proyecto implementa, de manera manual (sin librerías de grafos), los algoritmos solicitados en laboratorio:

- **BFS/DFS** para conexidad y componentes.
- **Coloreo BFS** para verificación de bipartición.
- **Dijkstra** para caminos mínimos.
- **Kruskal** para árbol de expansión mínima (MST).
- **Haversine** para calcular el peso geográfico de cada arista.

---

## Estructura del proyecto

- `airport.py`  
  Clase `Airport` con atributos: `code`, `name`, `city`, `country`, `latitude`, `longitude`.

- `utils.py`  
  Función `haversine(lat1, lon1, lat2, lon2)` para distancia en kilómetros.

- `graph.py`  
  Clase `Graph` con:
  - diccionario de aeropuertos
  - lista de adyacencia
  - deduplicación de aristas no dirigidas (A-B y B-A)
  - componentes (BFS)
  - conexidad
  - bipartición (coloreo BFS)
  - MST por componente (Kruskal)
  - Dijkstra
  - reconstrucción de camino
  - top 10 caminos mínimos más largos desde un nodo

- `loader.py`  
  Lector de `flights_final.csv`, creación de aeropuertos, cálculo de pesos con Haversine y carga al grafo.

- `map_view.py`  
  Visualización con `folium`:
  - mapa general de aeropuertos
  - mapa del camino mínimo entre dos nodos

- `main.py`  
  Menú por consola y flujo interactivo completo del laboratorio.

---

## Requisitos

- Python 3.10+
- Dependencias:
  - `folium`

Instalación sugerida:

```bash
pip install folium
```

---

## Cómo ejecutar

1. Colocar `flights_final.csv` en la raíz del proyecto (o indicar ruta al cargar).
2. Ejecutar:

```bash
python main.py
```

3. Usar el menú:
   - cargar grafo
   - consultar propiedades globales
   - seleccionar primer nodo
   - consultar top 10 caminos mínimos más largos
   - seleccionar segundo nodo
   - calcular camino mínimo
   - generar mapas HTML

---

## Flujo alineado con el laboratorio

El programa respeta el orden solicitado:

1. Se construye el grafo desde CSV.
2. Se consultan propiedades globales (resumen, conexidad, bipartición, MST).
3. Se ingresa el primer nodo (origen) y se calcula el top 10 de caminos mínimos más largos.
4. Se ingresa el segundo nodo (destino).
5. Se calcula y muestra el camino mínimo completo entre ambos.
6. Se puede generar mapa general y mapa del camino mínimo.

---

## Sustentación breve

- **¿Por qué BFS/DFS para conexidad?**  
  Porque permiten recorrer sistemáticamente los vértices alcanzables desde un nodo y separar componentes de forma eficiente en listas de adyacencia.

- **¿Por qué Dijkstra para caminos mínimos?**  
  Porque los pesos son no negativos (distancias geográficas), y Dijkstra encuentra rutas mínimas desde un origen a todos los destinos.

- **¿Por qué Kruskal para MST?**  
  Porque ordena aristas por peso y usa unión-búsqueda para evitar ciclos, construyendo un árbol de costo mínimo por componente.

- **¿Por qué Haversine para distancias?**  
  Porque modela la distancia sobre la superficie terrestre usando coordenadas latitud/longitud, apropiado para rutas aéreas globales.

---

## Restricciones cumplidas

- No se usa `networkx` ni librerías de grafos.
- No se delega la resolución automática de conexidad, bipartición, MST o Dijkstra.
- Se usan estructuras y módulos permitidos (`csv`, `math`, `heapq`, `collections`, `folium`).
- Implementación comentada y modular, lista para repositorio académico en GitHub.
