"""Menú principal para el laboratorio de Estructura de Datos II."""

from __future__ import annotations

from pathlib import Path
from typing import Optional

from graph import Graph
from loader import CSVLoaderError, load_graph_from_csv
from map_view import generate_airports_map, generate_shortest_path_map


def print_airport_info(graph: Graph, code: str) -> None:
    airport = graph.airports[code]
    print(f"  Código    : {airport.code}")
    print(f"  Nombre    : {airport.name}")
    print(f"  Ciudad    : {airport.city}")
    print(f"  País      : {airport.country}")
    print(f"  Latitud   : {airport.latitude:.6f}")
    print(f"  Longitud  : {airport.longitude:.6f}")


def ask_airport_code(graph: Graph, prompt: str) -> str:
    while True:
        code = input(prompt).strip().upper()
        if code in graph.airports:
            return code
        print("[!] Código no válido. Intenta nuevamente.")


def graph_loaded_or_warn(graph: Optional[Graph]) -> bool:
    if graph is None:
        print("[!] Primero debes cargar el grafo desde el CSV.")
        return False
    return True


def show_graph_summary(graph: Graph) -> None:
    print("\n--- Resumen del grafo ---")
    print(f"Vértices (aeropuertos): {graph.vertex_count()}")
    print(f"Aristas (rutas únicas): {graph.edge_count()}")


def show_connectivity(graph: Graph) -> None:
    components = graph.connected_components()
    print("\n--- Conexidad ---")
    if len(components) == 1:
        print("El grafo es conexo.")
        return

    print("El grafo NO es conexo.")
    print(f"Número de componentes: {len(components)}")
    for index, comp in enumerate(sorted(components, key=len, reverse=True), start=1):
        print(f"  Componente {index}: {len(comp)} vértices")


def show_bipartite(graph: Graph) -> None:
    is_bip, size = graph.is_bipartite_largest_component()
    print("\n--- Bipartición (componente más grande) ---")
    print(f"Tamaño de la componente evaluada: {size}")
    print("Es bipartito." if is_bip else "No es bipartito.")


def show_mst(graph: Graph) -> None:
    print("\n--- Árbol de expansión mínima por componente (Kruskal) ---")
    results = graph.mst_kruskal_by_component()
    total = 0.0
    for idx, result in enumerate(results, start=1):
        total += result.total_weight
        print(
            f"Componente {idx}: |V|={result.component_size}, "
            f"aristas MST={result.edges_used}, peso total={result.total_weight:.2f} km"
        )
    print(f"Peso total acumulado de todos los MST: {total:.2f} km")


def show_top10_from_source(graph: Graph, source: str) -> None:
    print("\n--- Nodo origen seleccionado ---")
    print_airport_info(graph, source)

    top10 = graph.top_k_longest_shortest_paths(source, k=10)
    if not top10:
        print("No hay aeropuertos alcanzables desde este nodo.")
        return

    print("\n--- Top 10 caminos mínimos más largos desde el origen ---")
    for idx, (code, distance) in enumerate(top10, start=1):
        airport = graph.airports[code]
        print(f"\n[{idx}] Distancia mínima: {distance:.2f} km")
        print_airport_info(graph, airport.code)


def show_shortest_path_between(graph: Graph, source: str, target: str) -> list[str]:
    dist, prev = graph.dijkstra(source)
    path = graph.reconstruct_path(prev, source, target)

    print("\n--- Camino mínimo entre nodos ---")
    if not path:
        print(f"No existe camino entre {source} y {target}.")
        return []

    print(f"Distancia total: {dist[target]:.2f} km")
    print("Secuencia del camino:")
    print(" -> ".join(path))

    print("\nInformación de cada vértice en el camino:")
    for code in path:
        print()
        print_airport_info(graph, code)

    return path


def print_menu() -> None:
    print(
        """
================ MENÚ LABORATORIO - RUTAS AÉREAS ================
1) Cargar grafo desde flights_final.csv
2) Ver resumen del grafo
3) Consultar conexidad y componentes
4) Consultar si es bipartito (componente más grande)
5) Calcular MST por componente
6) Ingresar primer nodo (aeropuerto origen)
7) Ver top 10 caminos mínimos más largos desde el primer nodo
8) Ingresar segundo nodo y ver camino mínimo entre ambos
9) Generar mapa general de aeropuertos
10) Generar mapa del camino mínimo actual
0) Salir
=================================================================
"""
    )


def main() -> None:
    graph: Optional[Graph] = None
    source_code: Optional[str] = None
    target_code: Optional[str] = None
    last_shortest_path: list[str] = []

    while True:
        print_menu()
        option = input("Selecciona una opción: ").strip()

        if option == "0":
            print("Programa finalizado.")
            break

        if option == "1":
            csv_input = input("Ruta del CSV [Enter = flights_final.csv]: ").strip() or "flights_final.csv"
            try:
                graph = load_graph_from_csv(csv_input)
                source_code = None
                target_code = None
                last_shortest_path = []
                print(f"[OK] Grafo cargado desde: {Path(csv_input).resolve()}")
                show_graph_summary(graph)
            except (FileNotFoundError, CSVLoaderError) as exc:
                print(f"[ERROR] {exc}")
            continue

        if not graph_loaded_or_warn(graph):
            continue

        if option == "2":
            show_graph_summary(graph)
        elif option == "3":
            show_connectivity(graph)
        elif option == "4":
            show_bipartite(graph)
        elif option == "5":
            show_mst(graph)
        elif option == "6":
            source_code = ask_airport_code(graph, "Ingresa código del primer nodo (origen): ")
            print("[OK] Nodo origen registrado.")
            show_top10_from_source(graph, source_code)
        elif option == "7":
            if not source_code:
                print("[!] Primero ingresa el primer nodo (opción 6).")
            else:
                show_top10_from_source(graph, source_code)
        elif option == "8":
            if not source_code:
                print("[!] Primero ingresa el primer nodo (opción 6).")
                continue
            target_code = ask_airport_code(graph, "Ingresa código del segundo nodo (destino): ")
            last_shortest_path = show_shortest_path_between(graph, source_code, target_code)
        elif option == "9":
            output = generate_airports_map(graph)
            print(f"[OK] Mapa general generado: {output}")
        elif option == "10":
            if not last_shortest_path:
                print("[!] Primero calcula un camino mínimo con la opción 8.")
                continue
            output = generate_shortest_path_map(graph, last_shortest_path)
            print(f"[OK] Mapa del camino mínimo generado: {output}")
        else:
            print("[!] Opción inválida. Selecciona un número del menú.")


if __name__ == "__main__":
    main()
