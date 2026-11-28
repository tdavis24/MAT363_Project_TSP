# implementation for displaying time comparison and accuracy of each algorithm
# implemented separately to improve readability of main.py by non-CS students

# import necessary libraries
import matplotlib.pyplot as ply
import numpy as np
from pathlib import Path

# import other necessary function
from visualizations.graph_visualization import calculate_tour_cost


# compare average runtimes for each algorithm
def plot_runtime_comparison(graph_sizes, runtimes, graph_name):

    nn_times = []
    custom_times = []

    # calculate average runtimes in milliseconds
    for runtime_dict in runtimes:
        nn_average = np.mean([
            float(t) for t in runtime_dict["nearest_neighbor"]
        ]) * 1000

        custom_average = np.mean([
            float(t) for t in runtime_dict["custom_algorithm"]
        ]) * 1000

        nn_times.append(nn_average)
        custom_times.append(custom_average)

    # plot runtimes
    ply.figure(figsize=(8, 5))

    ply.plot(graph_sizes, nn_times, marker="o",
             label="Nearest Neighbor")

    ply.plot(graph_sizes, custom_times, marker="o",
             label="Custom Algorithm")

    ply.title(f"Runtime Comparison - {graph_name}")
    ply.xlabel("Number of Vertices")
    ply.ylabel("Average Runtime (ms)")
    ply.xticks(graph_sizes)
    ply.legend()
    ply.grid(True)
    ply.tight_layout()

    # save graph
    output_dir = Path("Comparison_Results")
    output_dir.mkdir(exist_ok=True)

    filename = graph_name.lower().replace(" ", "_")
    ply.savefig(output_dir / f"runtime_{filename}.png")
    ply.close()

# compare total tour costs for each algorithm
def plot_cost_comparison(graph_sizes, graphs, nn_tours,
                         custom_tours, graph_name):

    nn_costs = []
    custom_costs = []

    # calculate the cost of each tour
    for i in range(len(graph_sizes)):
        nn_costs.append(
            calculate_tour_cost(graphs[i], nn_tours[i])
        )

        custom_costs.append(
            calculate_tour_cost(graphs[i], custom_tours[i])
        )

    # plot tour costs
    ply.figure(figsize=(8, 5))
    ply.plot(graph_sizes, nn_costs, marker="o",
             label="Nearest Neighbor")
    ply.plot(graph_sizes, custom_costs, marker="o",
             label="Custom Algorithm")

    ply.title(f"Tour Cost Comparison - {graph_name}")
    ply.xlabel("Number of Vertices")
    ply.ylabel("Total Tour Cost")
    ply.xticks(graph_sizes)
    ply.legend()
    ply.grid(True)
    ply.tight_layout()

    output_dir = Path("Comparison_Results")
    output_dir.mkdir(exist_ok=True)

    filename = graph_name.lower().replace(" ", "_")
    ply.savefig(output_dir / f"cost_{filename}.png")
    ply.close()

# compare each algorithm to the optimal brute force solution
def plot_accuracy_comparison(graph_sizes, graphs, nn_tours,
                             custom_tours, best_tours, graph_name):

    nn_errors = []
    custom_errors = []

    # calculate percentage above optimal cost
    for i in range(len(best_tours)):
        optimal_cost = calculate_tour_cost(graphs[i], best_tours[i])
        nn_cost = calculate_tour_cost(graphs[i], nn_tours[i])
        custom_cost = calculate_tour_cost(graphs[i], custom_tours[i])

        nn_errors.append(
            (nn_cost - optimal_cost) / optimal_cost * 100
        )

        custom_errors.append(
            (custom_cost - optimal_cost) / optimal_cost * 100
        )

    sizes = graph_sizes[:len(best_tours)]
    x = np.arange(len(sizes))

    # plot percentage errors
    ply.figure(figsize=(8, 5))
    ply.bar(x - 0.2, nn_errors, width=0.4,
            label="Nearest Neighbor")
    ply.bar(x + 0.2, custom_errors, width=0.4,
            label="Custom Algorithm")

    ply.title(f"Accuracy Comparison - {graph_name}")
    ply.xlabel("Number of Vertices")
    ply.ylabel("Percentage Above Optimal Cost")
    ply.xticks(x, sizes)
    ply.legend()
    ply.tight_layout()

    output_dir = Path("Comparison_Results")
    output_dir.mkdir(exist_ok=True)

    filename = graph_name.lower().replace(" ", "_")
    ply.savefig(output_dir / f"accuracy_{filename}.png")
    ply.close()

# compare algorithms on the special test graphs
def plot_special_comparison(graphs, nn_tours, custom_tours,
                            best_tours):

    nn_costs = []
    custom_costs = []
    best_costs = []

    for i in range(len(graphs)):
        nn_costs.append(
            calculate_tour_cost(graphs[i], nn_tours[i])
        )
        custom_costs.append(
            calculate_tour_cost(graphs[i], custom_tours[i])
        )
        best_costs.append(
            calculate_tour_cost(graphs[i], best_tours[i])
        )

    x = np.arange(len(graphs))

    ply.figure(figsize=(8, 5))

    ply.bar(x - 0.25, nn_costs, width=0.25,
            label="Nearest Neighbor")
    ply.bar(x, custom_costs, width=0.25,
            label="Custom Algorithm")
    ply.bar(x + 0.25, best_costs, width=0.25,
            label="Brute Force")

    ply.title("Special Graph Comparison")
    ply.ylabel("Total Tour Cost")
    ply.xticks(x, ["Uniform Graph", "Greedy Trap Graph"])
    ply.legend()
    ply.tight_layout()

    output_dir = Path("Comparison_Results")
    output_dir.mkdir(exist_ok=True)

    ply.savefig(output_dir / "special_graph_comparison.png")
    ply.close()