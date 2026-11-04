# implementation of the nearest-neighbor algorithm
# implemented separately to improve readability of main.py by non-CS students

"""
    Finds a tour for the Traveling Salesperson Problem using the nearest-neighbor algorithm

    Args:
        graph_matrix: Adjacency Matrix containing vertices and weighted edges
        start: Starting vertex

    Returns:
        List of vertices that represents the tour
"""
def nearest_neighbor(graph_matrix, start=0):

    number_of_vertices = len(graph_matrix)

    if not 0 <= start < number_of_vertices: # check if starting vertex is valid (between 0 and number of vertices)
        raise ValueError("Invalid starting vertex.")

    visited = {start} # create list of visited vertices to ensure every vertex is visited only once
    tour = [start] # create ordered list of vertices currently in the tour to be returned

    current = start

    while len(visited) < number_of_vertices: # algorithm runs while number of visited vertices is less than total number of vertices
        nearest = None
        min_cost = float("inf") # set inital min cost to positive infinity to ensure all possible edges are captured

        # examine all possible neighbors
        for vertex in range(number_of_vertices):
            if vertex not in visited:
                cost = graph_matrix[current][vertex]

                if cost < min_cost:
                    min_cost = cost
                    nearest = vertex

        if nearest is None or min_cost == float("inf"):
            raise ValueError("No valid TSP tour exists.")


"""
    Calculate the total cost of a TSP tour, including the return to the start

    Args:
        graph_matrix: Adjacency Matrix containing vertices and weighted edges
        tour: TSP tour found using nearest-neighbor algorithm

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