# implementation of the custom algorithm
# implemented separately to improve readability of main.py by non-CS students

# import necessary libraries
import math


"""
    Build a minimum spanning tree using Kruskal's algorithm

    Args:
        graph_matrix: Adjacency Matrix containing vertices and weighted edges

    Returns:
        A minimum spanning tree
"""
def build_mst(graph_matrix):

    number_of_vertices = len(graph_matrix)

    edges = []

    for i in range(number_of_vertices):
        for j in range(i + 1, number_of_vertices):
            weight = graph_matrix[i][j]

            if weight != float("inf"):
                edges.append((weight, i, j))

    edges.sort()

    parent = list(range(number_of_vertices))
    rank = [0] * number_of_vertices

    """
        Find the component a given vertex belongs to 

        Args:
            vertex: The vertex used to find it's component

        Returns:
            The root node of the found component
    """
    def find(vertex):
        if parent[vertex] != vertex:
            parent[vertex] = find(parent[vertex])
        return parent[vertex]

    """
        Combines two components if an edge connects them

        Args:
            vertex_1: First vertex to be checked
            vertex_2: Second vertex to be checked

        Returns:
            True/False depending on if the two vertices can be unioned
            If True, also union the two roots of the provided vertices
    """
    def union(vertex_1, vertex_2):
        root_vertex_1 = find(vertex_1)
        root_vertex_2 = find(vertex_2)

        if root_vertex_1 == root_vertex_2:
            return False

        if rank[root_vertex_1] < rank[root_vertex_2]:
            root_vertex_1, root_vertex_2 = root_vertex_2, root_vertex_1

        parent[root_vertex_2] = root_vertex_1

        if rank[root_vertex_1] == rank[root_vertex_2]:
            rank[root_vertex_1] += 1

        return True

    minimum_spanning_tree = [[] for _ in range(number_of_vertices)]
    edge_count = 0

    for weight, u, v in edges:
        if union(u,v):
            minimum_spanning_tree[u].append((v, weight))
            minimum_spanning_tree[v].append((u, weight))
            edge_count += 1

            if edge_count == number_of_vertices - 1:
                break

    if edge_count != number_of_vertices - 1:
        raise ValueError("No Minimum Spanning Tree exists on the provided graph.")

    return minimum_spanning_tree

"""
    Find the maximum weight simple path in a minimum spanning tree

    Args:
        mst: Minimum spanning tree used to find maximum weigth path

    Returns:
        Best path found in the MST
"""
def find_longest_path(mst):

    number_of_vertices = len(mst)
    best_path = []
    best_cost = -1

    for start in range(number_of_vertices):
        stack = [(start, -1, 0, [start])]

        while stack:
            current, previous, cost, path = stack.pop()

            if cost > best_cost:
                best_cost = cost
                best_path = path

            for neighbor, weight, in mst[current]:
                if neighbor != previous:
                    stack.append((
                        neighbor,
                        current,
                        cost + weight,
                        path + [neighbor]
                    ))

    return best_path

"""
    Since the longest path found using find_longest_path() does not guarantee a
    Hamiltonian cycle, we might still need to add the remaining vertices to complete the cycle,
    which is what this function does

    Args:
        graph_matrix: Adjacency Matrix containing vertices and weighted edges
        best_path: Current best_path found using find_longest_path

    Returns:
        A completed TSP tour
"""
def insert_remaining_vertices(graph_matrix, best_path):

    tour = best_path.copy()
    remaining_vertices = set(range(len(graph_matrix))) - set(tour)

    while remaining_vertices:
        best_increase = float("inf")
        best_vertex = None
        best_position = None

        for vertex in sorted(remaining_vertices):
            for i in range(len(tour)):
                vertex_1 = tour[i]
                vertex_2 = tour[(i + 1) % len(tour)]

                old_cost = graph_matrix[vertex_1][vertex_2]
                first_cost = graph_matrix[vertex_1][vertex]
                second_cost = graph_matrix[vertex][vertex_2]

                # only consider valid edges
                if any(cost == float("inf") for cost in (old_cost, first_cost, second_cost)):
                    continue

                increase = first_cost + second_cost - old_cost

                if increase < best_increase:
                    best_increase = increase
                    best_vertex = vertex
                    best_position = i + 1

        if best_vertex is None:
            raise ValueError("No valid TSP tour is available.")

        tour.insert(best_position, best_vertex)
        remaining_vertices.remove(best_vertex)

    return tour

"""
    Create a TSP tour using MST and then its longest weighted path

    Args:
        graph_matrix: Adjacency Matrix containing vertices and weighted edges
        start: Starting vertex (defaults to 0)
        
    Returns:
        List of vertices that represents the tour
"""
def custom_algorithm(graph_matrix, start=0):

    number_of_vertices = len(graph_matrix)

    minimum_spanning_tree = build_mst(graph_matrix)

    longest_path = find_longest_path(minimum_spanning_tree)

    tour = insert_remaining_vertices(graph_matrix, longest_path)

    # if starting vertex was not already in the path, rotate the completed MST tour
    if start in tour:
        index = tour.index(start)
        tour = tour[index:] + tour[:index]

    return tour