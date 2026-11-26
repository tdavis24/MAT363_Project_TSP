# IT 363 Project
# Comparison of algorithms used to tolve the Traveling Salesperson Problem (TSP)
# Comparing Nearest-neighbor algorithm and custom algorithm
#       The custom algorithm uses a minimum spanning tree as a baseline for creating a TSP tour

# Designed and created by: Tanner Davis | Josiah Domercant | Thomas Makransky

# import necessary libraries
import time as time # used to measure execution time for comparison of algorithms

# import implementation of other logic
from algorithms.nearest_neighbor import nearest_neighbor
from algorithms.brute_force import brute_force_solve
from algorithms.custom_algorithm import custom_algorithm
from graphs.random_graphs import (generate_normal_dist_graph, generate_random_graph)
from graphs.test_graphs import (generate_greedy_trap_graph, generate_uniform_graph)
from visualizations.graph_visualization import draw_tour_comparison

# set gloabl variables
SEED = 363 # used for random number generator initialization for reproducability
RANDOM_GRAPH_SIZES = [5, 10, 15, 20, 30, 40, 50] # used for time complexity comparison between both algorithms
NUM_INSTANCES = 10 # used to be able to take average runtime for the same algorithm on the same graph

# define helper function
"""
    Runs a TSP algorithm and measures the execution time

    Args:
        algorithm: TSP algorithm to execute
        graph_matrix: Adjacency matrix representing the graph

    Returns:
        tour: Generated TSP tour
        runtime: Execution time in seconds
"""
def test_algorithm(algorithm, graph_matrix):
    
    start_time = time.perf_counter()

    tour = algorithm(graph_matrix)

    end_time = time.perf_counter()

    runtime = end_time - start_time

    return tour, runtime



# generate the graphs used for algorithm testing
greedy_graph = generate_greedy_trap_graph(10)
uniform_graph = generate_uniform_graph(5, 1)

random_graphs = [0 for _ in range(len(RANDOM_GRAPH_SIZES))]
for size in RANDOM_GRAPH_SIZES:
    random_graphs[RANDOM_GRAPH_SIZES.index(size)] = generate_random_graph(SEED, size=size)

normal_dist_graphs = [0 for _ in range(len(RANDOM_GRAPH_SIZES))]
for size in RANDOM_GRAPH_SIZES:
    normal_dist_graphs[RANDOM_GRAPH_SIZES.index(size)] = generate_normal_dist_graph(SEED, size=size)
