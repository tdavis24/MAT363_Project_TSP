# IT 363 Project
# Comparison of algorithms used to tolve the Traveling Salesperson Problem (TSP)
# Comparing Nearest-neighbor algorithm and custom algorithm (currently thinking about using minimum spanning tress as the start of the algorithm)

# Designed and created by: Tanner Davis | Josiah Domercant | Thomas Makransky


# import necessary libraries
import numpy as np # used for random number generation
import time as time # used to measure execution time for comparison of algorithms
import matplotlib # used to generate visuals for algorithm comparison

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