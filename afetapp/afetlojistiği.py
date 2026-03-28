import heapq

def calculate_disaster_route(graph, start, end, blocked_roads):
    """
    Afet anında engellenmiş yolları (blocked_roads) dikkate alarak
    en güvenli rotayı hesaplayan Dijkstra simülasyonu.
    """
    queue = [(0, start, [])]
    visited = set()

    while queue:
        (cost, node, path) = heapq.heappop(queue)
        if node not in visited:
            visited.add(node)
            path = path + [node]
            if node == end:
                return (cost, path)

            for next_node, weight in graph.get(node, {}).items():
                # Eğer yol 'yol kapalı' veya 'köprü çöktü' olarak işaretlenmişse geçme
                if (node, next_node) in blocked_roads or (next_node, node) in blocked_roads:
                    continue
                heapq.heappush(queue, (cost + weight, next_node, path))

    return float("inf"), []

# Şehir Haritası Simülasyonu (Noktalar arası mesafe)
city_graph = {
    'Merkez': {'A': 5, 'B': 2},
    'A': {'Merkez': 5, 'C': 4, 'D': 2},
    'B': {'Merkez': 2, 'A': 8, 'D': 7},
    'C': {'A': 4, 'Hedef': 3},
    'D': {'A': 2, 'B': 7, 'Hedef': 1},
    'Hedef': {'C': 3, 'D': 1}
}

# Kullanıcıdan gelen bildirimle kapanan yollar (Örn: Köprü çöktü)
blocked = [('A', 'C'), ('B', 'D')]

cost, route = calculate_disaster_route(city_graph, 'Merkez', 'Hedef', blocked)
print(f"Güvenli Rota: {' -> '.join(route)} | Toplam Mesafe: {cost}")