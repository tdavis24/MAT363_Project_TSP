# implementation for test graph generation (used for testing if custom implmentation succeeds on different types of grpahs)
# implemented separately to improve readability of main.py by non-CS students

"""
    Generate a graph where every edge has the same weight

    Args:
        size: Number of vertices
        weight: Uniform weight of all the edges

    Returns:
        An n x n adjacency matrix
"""
def generate_uniform_graph(size=5, weight=1):

    matrix = [[0 for _ in range(size)] for _ in range(size)]

    for i in range(size):
        for j in range((i + 1), size):

            matrix[i][j] = weight
            matrix[j][i] = weight

    return matrix

"""
    Generate a graph with an expensive closing edge ( a greedy trap)

    Args:
        size: Number of vertices

    Returns:
        An n x n adjacency matrix
"""
def generate_greedy_trap_graph(size=5):

    matrix = [[0 for _ in range(size)] for _ in range(size)]

    for i in range(size):
        for j in range((i + 1), size):

            matrix[i][j] = 1
            matrix[j][i] = 1

    matrix[0][size - 1] = 10
    matrix[size - 1][0] = 10

    return matrix