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
from visualizations.comparison_visualization import (
    plot_runtime_comparison,
    plot_cost_comparison,
    plot_accuracy_comparison,
    plot_special_comparison
)

# set gloabl variables
SEED = 363 # used for random number generator initialization for reproducability
RANDOM_GRAPH_SIZES = [5, 10, 12, 15, 20, 30, 40, 50] # used for time complexity comparison between both algorithms
NUM_INSTANCES = 10 # used to be able to take average runtime for the same algorithm on the same graph

# define helper functions
"""
    Runs a TSP algorithm and measures the execution time

    Args:
        algorithm: TSP algorithm to execute
        graph_matrix: Adjacency matrix representing the graph
        runtime_dict: Dictionary to store the runtime
        algorithm_name: Name of the algorithm for dict lookup

    Returns:
        tour: Generated TSP tour
"""
def test_algorithm(algorithm, graph_matrix, runtime_dict, algorithm_name):
    
    start_time = time.perf_counter()

    tour = algorithm(graph_matrix)

    end_time = time.perf_counter()

    runtime = end_time - start_time

    runtime_dict[algorithm_name].append(f"{runtime:08f}")

    return tour

"""
    Creates a dictionary to store runtimes for multiple executions of an given algorithm on a single graph

    Returns:
        A dict object that stores runtimes for each algorithm
"""
def initialize_runtime_dict():
    return {
        "nearest_neighbor": [],
        "custom_algorithm": []
    }


# generate the graphs used for algorithm testing
greedy_graph = generate_greedy_trap_graph(10)
uniform_graph = generate_uniform_graph(5, 1)

random_graphs = [0 for _ in range(len(RANDOM_GRAPH_SIZES))]
for size in RANDOM_GRAPH_SIZES:
    random_graphs[RANDOM_GRAPH_SIZES.index(size)] = generate_random_graph(SEED, size=size)

normal_dist_graphs = [0 for _ in range(len(RANDOM_GRAPH_SIZES))]
for size in RANDOM_GRAPH_SIZES:
    normal_dist_graphs[RANDOM_GRAPH_SIZES.index(size)] = generate_normal_dist_graph(SEED, size=size)

# generate dictionaries to store runtimes for each graph
greedy_graph_runtimes = initialize_runtime_dict()
uniform_graph_runtimes = initialize_runtime_dict()

random_graphs_runtimes = [
    initialize_runtime_dict() for _ in RANDOM_GRAPH_SIZES
]

normal_dist_graphs_runtimes =[
    initialize_runtime_dict() for _ in RANDOM_GRAPH_SIZES
]


# generate containers for the tours
nn_tour_greedy = []
custom_tour_greedy = []
nn_tour_uniform = []
custom_tour_uniform = []
nn_tours_random = [0 for _ in RANDOM_GRAPH_SIZES]
nn_tours_normal_dist = [0 for _ in RANDOM_GRAPH_SIZES]
custom_tours_random = [0 for _ in RANDOM_GRAPH_SIZES]
custom_tours_normal_dist = [0 for _ in RANDOM_GRAPH_SIZES]

# generate tours and calculate runtimes
for _ in range(NUM_INSTANCES):
    nn_tour_greedy = test_algorithm(nearest_neighbor, greedy_graph, greedy_graph_runtimes, "nearest_neighbor")
    nn_tour_uniform = test_algorithm(nearest_neighbor, uniform_graph, uniform_graph_runtimes, "nearest_neighbor")
    custom_tour_greedy = test_algorithm(custom_algorithm, greedy_graph, greedy_graph_runtimes, "custom_algorithm")
    custom_tour_uniform = test_algorithm(custom_algorithm, uniform_graph, uniform_graph_runtimes, "custom_algorithm")

for index in range(len(RANDOM_GRAPH_SIZES)):
    for _ in range(NUM_INSTANCES):
        nn_tours_random[index] = test_algorithm(nearest_neighbor, random_graphs[index], random_graphs_runtimes[index], "nearest_neighbor")
        nn_tours_normal_dist[index] = test_algorithm(nearest_neighbor, normal_dist_graphs[index], normal_dist_graphs_runtimes[index], "nearest_neighbor")
        custom_tours_random[index] = test_algorithm(custom_algorithm, random_graphs[index], random_graphs_runtimes[index], "custom_algorithm")
        custom_tours_normal_dist[index] = test_algorithm(custom_algorithm, normal_dist_graphs[index], normal_dist_graphs_runtimes[index], "custom_algorithm")


# brute force solve each graph for comparison
best_tour_greedy, _ = brute_force_solve(greedy_graph)
best_tour_uniform, _ = brute_force_solve(uniform_graph)

best_tours_random = [0 for _ in range(3)] # brute force the first 3 random graphs, otherwise program runtime skyrockets due to O(n!) time complexity
best_tours_normal_dist = [0 for _ in range(3)] # brute force the first 3 normal distribution graphs, otherwise program runtime skyrockets due to O(n!) time complexity

for index in range(3):
    best_tours_random[index], _ = brute_force_solve(random_graphs[index])
    best_tours_normal_dist[index], _ = brute_force_solve(normal_dist_graphs[index])


# save graphs and tour comparison as HTML 
draw_tour_comparison(
    greedy_graph,
    SEED,
    nn_tour_greedy,
    custom_tour_greedy,
    best_tour_greedy,
    "TSP Graph - Greedy Graph",
    "HTML/greedy_graph"
)

draw_tour_comparison(
    uniform_graph,
    SEED,
    nn_tour_uniform,
    custom_tour_uniform,
    best_tour_uniform,
    "TSP Graph - Uniform Graph",
    "HTML/uniform_graph"
)

for index in range(3):
    draw_tour_comparison(
        random_graphs[index],
        SEED,
        nn_tours_random[index],
        custom_tours_random[index],
        best_tours_random[index],
        "TSP Graph - Random Graph",
        f"HTML/random_graph/{RANDOM_GRAPH_SIZES[index]}_vertices"
    )

    draw_tour_comparison(
        normal_dist_graphs[index],
        SEED,
        nn_tours_normal_dist[index],
        custom_tours_normal_dist[index],
        best_tours_normal_dist[index],
        "TSP Graph - Normal Distribution",
        f"HTML/normal_dist_graph/{RANDOM_GRAPH_SIZES[index]}_vertices"
    )

for size in RANDOM_GRAPH_SIZES[3:]:
    draw_tour_comparison(
            random_graphs[RANDOM_GRAPH_SIZES.index(size)],
            SEED,
            nn_tours_random[RANDOM_GRAPH_SIZES.index(size)],
            custom_tours_random[RANDOM_GRAPH_SIZES.index(size)],
            graph_name="TSP Graph - Random Graph",
            output_dir=f"HTML/random_graph/{size}_vertices"
        )
    
    draw_tour_comparison(
        normal_dist_graphs[RANDOM_GRAPH_SIZES.index(size)],
        SEED,
        nn_tours_normal_dist[RANDOM_GRAPH_SIZES.index(size)],
        custom_tours_normal_dist[RANDOM_GRAPH_SIZES.index(size)],
        graph_name="TSP Graph - Normal Distribution",
        output_dir=f"HTML/normal_dist_graph/{size}_vertices"
    )

# compare runtimes for random and normal distribution graphs
plot_runtime_comparison(
    RANDOM_GRAPH_SIZES,
    random_graphs_runtimes,
    "Random Graphs"
)

plot_runtime_comparison(
    RANDOM_GRAPH_SIZES,
    normal_dist_graphs_runtimes,
    "Normal Distribution Graphs"
)

# compare tour costs
plot_cost_comparison(
    RANDOM_GRAPH_SIZES,
    random_graphs,
    nn_tours_random,
    custom_tours_random,
    "Random Graphs"
)

plot_cost_comparison(
    RANDOM_GRAPH_SIZES,
    normal_dist_graphs,
    nn_tours_normal_dist,
    custom_tours_normal_dist,
    "Normal Distribution Graphs"
)

# compare accuracy against brute force
plot_accuracy_comparison(
    RANDOM_GRAPH_SIZES,
    random_graphs,
    nn_tours_random,
    custom_tours_random,
    best_tours_random,
    "Random Graphs"
)

plot_accuracy_comparison(
    RANDOM_GRAPH_SIZES,
    normal_dist_graphs,
    nn_tours_normal_dist,
    custom_tours_normal_dist,
    best_tours_normal_dist,
    "Normal Distribution Graphs"
)

# compare special test graphs
plot_special_comparison(
    [uniform_graph, greedy_graph],
    [nn_tour_uniform, nn_tour_greedy],
    [custom_tour_uniform, custom_tour_greedy],
    [best_tour_uniform, best_tour_greedy]
)

print("Comparison graphs saved.")