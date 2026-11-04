# implementation for brute forcing the TSP
# implemented separately to improve readability of main.py by non-CS students


# import necessary libraries
from itertools import permutations # used to brute force solve smaller graphs for comparison to guaranteed best solution

"""
    Brute force solve the Traveling Salesperson Problem

    Args:
        graph_matrix: Adjacency Matrix containing vertices and weighted edges
        start: Starting vertex

    Returns:
        List of vertices that represents the tour
        Cost of the tour
"""
def brute_force_solve(graph_matrix, start=0):

    number_of_vertices = len(graph_matrix)
    best_cost = float("inf")
    best_tour = None

    vertices = [v for v in range(number_of_vertices) if v != start]

    for perm in permutations(vertices):

        tour = [start] + list(perm)

        cost = sum(
            graph_matrix[tour[i]][tour[(i + 1) % number_of_vertices]]
            for i in range(number_of_vertices)
        )

        if cost < best_cost:
            best_cost = cost
            best_tour = tour

    return best_tour, best_cost