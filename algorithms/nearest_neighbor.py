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

        tour.append(nearest)
        visited.add(nearest)
        current = nearest

    return tour