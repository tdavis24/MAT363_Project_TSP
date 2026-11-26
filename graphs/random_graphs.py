# implementation for random graph generation
# implemented separately to improve readability of main.py by non-CS students

# import necessary libraries
import random


"""
    Generates a pseudo-randomized complete graph

    Args:
        seed: Seed used for random number generator initialization for reproducability
        size: Number of vertices for the graph
        min_weight: The minimum weight of an edge
        max_weight: The maximum weight of an edge

    Returns:
        An adjacency matrix for the graph (size n x n)
"""
def generate_random_graph(seed, size, min_weight=1, max_weight=100):
    
    rand = random.Random(seed) # seed random number generator for reproducability

    matrix = [[0 for _ in range(size)] for _ in range(size)]

    for i in range(size):
        for j in range((i + 1), size):

            weight = rand.randint(min_weight, max_weight)

            matrix[i][j] = weight
            matrix[j][i] = weight

    return matrix

"""
    Generate a graph with edge weights using a normal distribution, to test if algorithms succeed with values that are closer together

    Args:
        seed: Seed used for random number generator initialization for reproducability
        size: Number of vertices for the graph
        mean: Value edge weights should be clustered around
        std_dev: Deviation of edge weights from the mean
        min_weight: The minimum weight of an edge
        max_weight: The maximum weight of an edge
        
    Returns:
        An adjacency matrix for the graph (size n x n)
"""
def generate_normal_dist_graph(seed, size, mean=50, std_dev=15, min_weight=1, max_weight=100):

    rand = random.Random(seed)

    matrix = [[0 for _ in range(size)] for _ in range(size)]

    for i in range(size):
        for j in range((i + 1), size):

            weight = round(rand.gauss(mean, std_dev))

            weight = max(min_weight, min(max_weight, weight))

            matrix[i][j] = weight
            matrix[j][i] = weight

    return matrix