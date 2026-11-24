# implementation for displaying graphs in a reader-friendly format (instead of an adjacency matrix)
# implemented separately to improve readability of main.py by non-CS students

# import necessary libraries
import networkx as nx
import numpy as np
import matplotlib.pyplot as plt

"""
    Converts an adjacency matric into a NetworkX graph

    Args:
        graph_matrix: Adjacency Matrix containing vertices and weighted edges

    Returns:
        An n x n NetworkX graph
"""
def build_graph(graph_matrix):

    number_of_vertices = len(graph_matrix)

    graph = nx.Graph()

    graph.add_nodes_from(range(number_of_vertices))

    for i in range(number_of_vertices):
        for j in range(i + 1, number_of_vertices):
            weight = graph_matrix[i][j]

            graph.add_edge(i, j, weight=weight)

    return graph

"""
    Get the edges from a complete Traveling Salesperson tour

    Args:
        tour: Ordered list of vertices from the tour

    Returns:
        The edges from the TSP tour
"""
def get_tour_edges(tour):

    return {
        tuple(sorted((tour[i], tour[(i + 1) % len(tour)])))
        for i in range(len(tour))
    }

"""
    Calculate the total cost of a TSP tour, including the return to the start

    Args:
        graph_matrix: Adjacency Matrix containing vertices and weighted edges
        tour: TSP tour found

    Returns:
        Cost of TSP tour
"""
def calculate_tour_cost(graph_matrix, tour):
    
    total_cost = 0
    tour_length = len(tour)

    for i in range(tour_length):
        current = tour[i]
        next_vertex = tour[(i + 1) % tour_length]

        weight = graph_matrix[current][next_vertex]

        if weight == float("inf"):
            raise ValueError("Missing edge from tour")

        total_cost += weight

    return total_cost

"""
    Draw one part of the final visualization

    Args:
        ax: Position in the final visualization
        graph: NetworkX graph
        positions: Positions of the parts of the grpah
        title: Title of the graph
        tour_edges: Edges of the tour (None if initial graph)
        route_color: Color used to display the tour (None if initial graph)
"""
def draw_panel(ax, graph, positions, title, tour_edges=None, route_color=None):

    # draw all edges in the background
    nx.draw_networkx_edges(
        graph,
        positions,
        ax=ax,
        edge_color="lightgray",
        width=1.5
    )

    # highlight the selected tour if necessary
    if tour_edges:
        nx.draw_networkx_edges(
            graph,
            positions,
            ax=ax,
            edgelist=list(tour_edges),
            edge_color=route_color,
            width=3
        )

    # display nodes and labels (starting at 1)
    nx.draw_networkx_nodes(
        graph,
        positions,
        ax=ax,
        node_color="lightblue",
        node_size=700
    )

    labels = {node: node + 1 for node in graph.nodes()}

    nx.draw_networkx_labels(
        graph,
        positions,
        labels=labels,
        ax=ax,
        font_size=11
    )

    # display edge weights
    weights = nx.get_edge_attributes(graph, "weight")

    nx.draw_networkx_edge_labels(
        graph,
        positions,
        edge_labels=weights,
        ax=ax,
        font_size=8
    )

    ax.set_title(title)
    ax.axis("off")

"""
    Used to draw the comparison between solutions to TSP

    Args:
        graph_matrix: Adjacency matrix of the graph
        seed: Random seed used for reproducability
        nn_tour: Tour found using nearest_neighbor
        custom_tour: Tour found using custom algorithm
        graph_name: Name of the visualization (Default = "TSP Graph")
"""
def draw_tour_comparison(
        graph_matrix,
        seed,
        nn_tour,
        custom_tour,
        graph_name="TSP Graph"
):    
    graph = build_graph(graph_matrix)

    # calculate the positions once so everything is positioned exactly the same between subgraphs
    positions = nx.spring_layout(graph, seed=seed)

    # get the edges from each algorithms' tour
    nn_edges = get_tour_edges(nn_tour)
    custom_edges = get_tour_edges(custom_tour)

    shared_edges = nn_edges & custom_edges
    nn_only_edges = nn_edges - shared_edges
    custom_only_edges = custom_edges - shared_edges

    # create three panels for visualizations
    fig, axes = plt.subplots(1, 3, figsize=(24,9))

    # draw combined comparison
    draw_panel(
        axes[0],
        graph,
        positions,
        "Combined Tours",
    )

    # highlight the unique edges for each algorithm
    nx.draw_networkx_edges(
        graph,
        positions,
        ax=axes[0],
        edgelist=list(nn_only_edges),
        edge_color="red",
        width=3,
        label="Nearest Neighbor"
    )

    nx.draw_networkx_edges(
        graph,
        positions,
        ax=axes[0],
        edgelist=list(custom_only_edges),
        edge_color="blue",
        width=3,
        label="Custom Algorithm"
    )

    # highlight shared edges for algorithms
    nx.draw_networkx_edges(
        graph,
        positions,
        ax=axes[0],
        edgelist=list(shared_edges),
        edge_color="purple",
        width=3,
        label="Shared Edges"
    )

    # relabel edge weights
    weights = nx.get_edge_attributes(graph, "weight")

    nx.draw_networkx_edge_labels(
        graph,
        positions,
        ax=axes[0],
        edge_labels=weights,
        font_size=8
    )

    # display the legend for this subgraph
    axes[0].legend(loc="upper right", fontsize=8)

    # draw Nearest-Neighbor only graph
    draw_panel(
        axes[1],
        graph,
        positions,
        "Nearest Neighbor",
        nn_edges,
        "red"
    )

    # draw custom algorithm only graph
    draw_panel(
        axes[2],
        graph,
        positions,
        "Custom Algorithm",
        custom_edges,
        "blue"
    )

    # calculate tour costs
    nn_cost = calculate_tour_cost(graph_matrix, nn_tour)
    custom_cost = calculate_tour_cost(graph_matrix, custom_tour)

    # add statistics below the graphs
    stats = (
        f"Nearest-Neighbor Cost: {nn_cost}\n"
        f"Custom Algorithm Cost: {custom_cost}"
    )

    fig.suptitle(graph_name, fontsize=16)
    fig.text(0.5, 0.04, stats, ha="center", fontsize=11)

    plt.tight_layout(rect=[0, 0.12, 1, 0.92])
    plt.show()