from typing import Dict, Tuple, List, Optional
import heapq
from .models import Route, RouteNode


# search routes
def get_node_by_route_and_code(route_name: str, airport_code: str) -> Optional[RouteNode]:
    try:
        route = Route.objects.get(name__iexact=route_name)
    except Route.DoesNotExist:
        return None
    return route.nodes.filter(airport_code__iexact=airport_code).first()

# fetch nth node
def get_nth_node(route_name: str, airport_code: str, n: int, direction: str):
    """
    Return the RouteNode that is n positions left or right of the node with airport_code in the route.
    direction: "left" or "right"
    """
    try:
        route = Route.objects.get(name__iexact=route_name)
    except Route.DoesNotExist:
        return None, "Route not found"

    # find the node(s) matching airport_code in the route
    nodes = route.nodes.order_by("position")
    try:
        current = nodes.get(airport_code__iexact=airport_code)
    except RouteNode.DoesNotExist:
        return None, "Airport code not found in the route"

    target_pos = current.position - n if direction == "left" else current.position + n
    target = nodes.filter(position=target_pos).first()
    if not target:
        return None, f"No node at position {target_pos} (out of range)"
    return target, None

# fetch longest duration
def get_longest_node(route_name: str):
    """Return the node (airport) with maximum duration_to_next within the route."""
    try:
        route = Route.objects.get(name__iexact=route_name)
    except Route.DoesNotExist:
        return None, "Route not found"

    # exclude null durations (e.g., last node)
    node = route.nodes.exclude(duration_to_next__isnull=True).order_by("-duration_to_next").first()
    if not node:
        return None, "No duration data in this route"
    return node, None

# build graph from all routes
def build_graph_all_routes():
    """
    Build adjacency map from all stored routes. The graph is directed:
    graph[u] = list of (v, weight) pairs
    """
    graph = {}
    nodes = RouteNode.objects.order_by("route", "position")
    # For each route, create edges from position -> next position
    current_route = None
    route_nodes = []
    for rn in nodes:
        if current_route != rn.route_id:
            # flush previous route
            route_nodes = []
            current_route = rn.route_id
        route_nodes.append(rn)

        # When we have at least two in route_nodes, create edge from prev -> current using prev.duration_to_next
        if len(route_nodes) >= 2:
            prev = route_nodes[-2]
            cur = route_nodes[-1]
            if prev.duration_to_next is not None:
                u, v, w = prev.airport_code.upper(), cur.airport_code.upper(), prev.duration_to_next
                graph.setdefault(u, []).append((v, w))
    return graph

# Dijkstra's algorithm for shortest path
def dijkstra(graph: Dict[str, List[Tuple[str, int]]], start: str, end: str):
    """Return (distance, path list) or (None, None) if unreachable."""
    start, end = start.upper(), end.upper()
    if start == end:
        return 0, [start]

    # min-heap: (dist, node, path)
    pq = [(0, start, [start])]
    visited = {}

    while pq:
        dist, node, path = heapq.heappop(pq)
        if node in visited and visited[node] <= dist:
            continue
        visited[node] = dist
        if node == end:
            return dist, path
        for neighbor, weight in graph.get(node, []):
            if neighbor in visited and visited[neighbor] <= dist + weight:
                continue
            heapq.heappush(pq, (dist + weight, neighbor, path + [neighbor]))

    return None, None

# fetch shortest path
def shortest_path_between(start: str, end: str):
    graph = build_graph_all_routes()
    dist, path = dijkstra(graph, start, end)
    if dist is None:
        return None, None, "No path found"
    return dist, path, None
