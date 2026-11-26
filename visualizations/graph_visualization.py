# implementation for displaying graphs in a reader-friendly format (instead of an adjacency matrix)
# implemented separately to improve readability of main.py by non-CS students

# import necessary libraries
import networkx as nx
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import os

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

        total_cost += weight

    return total_cost

"""
    Create a Plotly trace containing graph edges

    Args:
        graph: NetworkX graph
        positions: Positions of the graph vertices
        edges: Edges to display (None means all edges)
        color: Color of the edges
        width: Width of the edges
        show_legend: Whether the edges should appear in the legend
        name: Name displayed in the legend

    Returns:
        A Plotly edge trace
"""
def create_edge_trace(
    graph,
    positions,
    edges=None,
    color="lightgray",
    width=1.5,
    show_legend=False,
    name=None
):

    if edges is None:
        edges = list(graph.edges())

    edges_x_coords = []
    edges_y_coords = []

    for start_vertex, end_vertex in edges:

        vertex1_x, vertex1_y = positions[start_vertex]
        vertex2_x, vertex2_y = positions[end_vertex]

        edges_x_coords.extend([vertex1_x, vertex2_x, None])
        edges_y_coords.extend([vertex1_y, vertex2_y, None])

    return go.Scatter(
        x=edges_x_coords,
        y=edges_y_coords,
        mode="lines",
        line=dict(
            color=color,
            width=width
        ),
        hoverinfo="none",
        showlegend=show_legend,
        name=name
    )

"""
    Create a Plotly trace displaying edge weights

    Args:
        graph: NetworkX graph
        positions: Positions of the graph vertices
        edges: Edges whose weights should be displayed

    Returns:
        A Plotly edge-weight trace
"""
def create_weight_trace(graph, positions, edges):

    edges_x_coords = []
    edges_y_coords = []
    labels = []

    for start_vertex, end_vertex in edges:

        vertex1_x, vertex1_y = positions[start_vertex]
        vertex2_x, vertex2_y = positions[end_vertex]

        edges_x_coords.append((vertex1_x + vertex2_x) / 2)
        edges_y_coords.append((vertex1_y + vertex2_y) / 2)

        labels.append(str(graph[start_vertex][end_vertex]["weight"]))

    return go.Scatter(
        x=edges_x_coords,
        y=edges_y_coords,
        mode="text",
        text=labels,
        textposition="middle center",
        textfont=dict(size=20, color="black"),
        hoverinfo="none",
        showlegend=False
    )


"""
    Create a Plotly trace displaying graph vertices.

    Args:
        graph: NetworkX graph
        positions: Positions of the graph vertices

    Returns:
        A Plotly node trace.
"""
def create_node_trace(graph, positions):

    edges_x_coords = [
        positions[node][0]
        for node in graph.nodes()
    ]

    edges_y_coords = [
        positions[node][1]
        for node in graph.nodes()
    ]

    labels = [
        node + 1
        for node in graph.nodes()
    ]

    return go.Scatter(
        x=edges_x_coords,
        y=edges_y_coords,
        mode="markers+text",
        text=labels,
        textposition="middle center",
        marker=dict(
            size=35,
            color="lightblue",
            line=dict(
                width=1,
                color="black"
            )
        ),
        hovertemplate="Vertex %{text}<extra></extra>",
        showlegend=False
    )


"""
    Create an individual graph visualization

    Args:
        graph: NetworkX graph
        positions: Positions of the graph vertices
        title: Title of the visualization
        tour_edges: Edges belonging to the selected tour
        route_color: Color used to highlight the tour
        weight_edges: Edges whose weights should be displayed (None means no weights)

    Returns:
        A Plotly figure
"""
def create_graph_figure(
    graph,
    positions,
    title,
    tour_edges=None,
    route_color=None,
    weight_edges=None
):

    fig = go.Figure()

    # draw all graph edges in the background
    fig.add_trace(
        create_edge_trace(
            graph,
            positions
        )
    )

    # highlight the selected tour
    if tour_edges:

        fig.add_trace(
            create_edge_trace(
                graph,
                positions,
                edges=tour_edges,
                color=route_color,
                width=4
            )
        )

    # draw graph vertices
    fig.add_trace(
        create_node_trace(
            graph,
            positions
        )
    )

    # display selected edge weights
    if weight_edges is not None and len(weight_edges) > 0:

        fig.add_trace(
            create_weight_trace(
                graph,
                positions,
                weight_edges
            )
        )

    # configure visualization layout
    fig.update_layout(
        title=title,
        showlegend=False,
        plot_bgcolor="white",
        width=800,
        height=650,
        margin=dict(
            l=20,
            r=20,
            t=60,
            b=20
        ),
        xaxis=dict(
            visible=False
        ),
        yaxis=dict(
            visible=False,
            scaleanchor="x",
            scaleratio=1
        )
    )

    return fig

"""
    Draw and save the comparison between solutions to TSP

    Args:
        graph_matrix: Adjacency matrix of the graph
        seed: Random seed used for reproducability
        nn_tour: Tour found using nearest_neighbor
        custom_tour: Tour found using custom algorithm
        best_tour: Best tour found by brute force
        graph_name: Name of the visualization (Default = "TSP Graph")
        output_dir: Output folder for visualizations to be saved to (Default = "visualizations")
"""
def draw_tour_comparison(
        graph_matrix,
        seed,
        nn_tour,
        custom_tour,
        best_tour=None,
        graph_name="TSP Graph",
        output_dir="HTML"
):    
    
    graph = build_graph(graph_matrix)

    number_of_vertices = len(graph_matrix)

    # calculate the positions once so everything is positioned exactly the same between subgraphs
    positions = nx.spring_layout(graph, seed=seed)

    # get the edges from each algorithms' tour
    nn_edges = get_tour_edges(nn_tour)
    custom_edges = get_tour_edges(custom_tour)
    if best_tour:
        best_edges = get_tour_edges(best_tour)

    # identify unique and shared edges
    shared_edges = nn_edges & custom_edges
    nn_only_edges = nn_edges - shared_edges
    custom_only_edges = custom_edges - shared_edges

    # determine which edge weights should be displayed
        # if n < 10, display all edge weights
        # if n> 10, only display edge weights from the tours
    if number_of_vertices < 10:
        all_edge_weights = list(graph.edges())

        initial_edge_weights = all_edge_weights
        combined_edge_weights = all_edge_weights
        nn_edge_weights = all_edge_weights
        custom_edge_weights = all_edge_weights
        if best_tour:
            best_edge_weights = all_edge_weights
    else:
        initial_edge_weights = []

        combined_edge_weights = list(nn_edges | custom_edges)
        nn_edge_weights = list(nn_edges)
        custom_edge_weights = list(custom_edges)
        if best_tour:
            best_edge_weights = list(best_edges)

    # calculate tour costs
    nn_cost = calculate_tour_cost(graph_matrix, nn_tour)
    custom_cost = calculate_tour_cost(graph_matrix, custom_tour)

    # draw the initial graph
    initial_fig = create_graph_figure(
        graph,
        positions,
        "Initial Graph",
        weight_edges=initial_edge_weights
    )

    # draw Nearest-Neighbor graph
    nn_fig = create_graph_figure(
        graph,
        positions,
        "Nearest Neighbor",
        tour_edges=nn_edges,
        route_color="red",
        weight_edges=nn_edge_weights
    )

    # draw custom algorithm graph
    custom_fig = create_graph_figure(
        graph,
        positions,
        "Custom Algorithm",
        tour_edges=custom_edges,
        route_color="blue",
        weight_edges=custom_edge_weights
    )

    # draw brute force graph if one is available
    if best_tour:
        best_fig = create_graph_figure(
            graph,
            positions,
            "Brute Force Tour",
            tour_edges=best_edges,
            route_color="magenta",
            weight_edges=best_edge_weights
        )

    # draw combined graph
    combined_fig = go.Figure()

    # draw all graph edges in the background (to be colored over)
    combined_fig.add_trace(
        create_edge_trace(
            graph,
            positions
        )
    )

    # highlight Nearest Neighbor edges
    combined_fig.add_trace(
        create_edge_trace(
            graph,
            positions,
            edges=list(nn_only_edges),
            color="red",
            width=4,
            show_legend=True,
            name="Nearest Neighbor"
        )
    )

    # highlight custom algorithm
    combined_fig.add_trace(
        create_edge_trace(
            graph,
            positions,
            edges=list(custom_only_edges),
            color="blue",
            width=4,
            show_legend=True,
            name="Custom Algorithm"
        )
    )

    # highight shared edges
    combined_fig.add_trace(
        create_edge_trace(
            graph,
            positions,
            edges=list(shared_edges),
            color="purple",
            width=4,
            show_legend=True,
            name="Shared Edges"
        )
    )

    # draw graph vertices
    combined_fig.add_trace(
        create_node_trace(
            graph,
            positions
        )
    )

    # display selected edge weights
    if combined_edge_weights:
        combined_fig.add_trace(
            create_weight_trace(
                graph,
                positions,
                combined_edge_weights
            )
        )

    # display legend and configure layout
    combined_fig.update_layout(
        title="Combined Tours",
        showlegend=True,
        legend=dict(
            x=1,
            y=1,
            xanchor="right",
            yanchor="top"
        ),
        plot_bgcolor="white",
        width=900,
        height=700,
        margin=dict(
            l=20,
            r=20,
            t=60,
            b=120
        ),
        xaxis=dict(
            visible=False
        ),
        yaxis=dict(
            visible=False,
            scaleanchor="x",
            scaleratio=1
        )
    )

    # add statistics below the graph
    stats = (
        f"Nearest-Neighbor Cost: {nn_cost}<br>"
        f"Custom Algorithm Cost: {custom_cost}"
    )

    combined_fig.add_annotation(
        text=stats,
        x=0.5,
        y=-0.15,
        xref="paper",
        yref="paper",
        showarrow=False,
        font=dict(
            size=13
        )
    )

    # save all visualizations

    # make output folder if it doesn't exist
    os.makedirs(
        output_dir,
        exist_ok=True
    )

    # save each visualization as an individual file
    initial_fig.write_html(
        os.path.join(output_dir, "initial_graph.html"),
        include_plotlyjs=True
    )

    nn_fig.write_html(
        os.path.join(output_dir, "nearest_neighbor.html"),
        include_plotlyjs=True
    )

    custom_fig.write_html(
        os.path.join(output_dir, "custom_algorithm.html"),
        include_plotlyjs=True
    )

    if best_tour:
        best_fig.write_html(
            os.path.join(output_dir, "best_tour.html"),
            include_plotlyjs=True
        )

    combined_fig.write_html(
        os.path.join(output_dir, "combined_tours.html"),
        include_plotlyjs=True
    )