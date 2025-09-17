
import random

class AntColony:
    def __init__(self, num_ants, num_cities, distance_matrix):
        self.num_ants = num_ants
        self.num_cities = num_cities
        self.distance_matrix = distance_matrix
        self.pheromone_trails = self.initialize_pheromone_trails()
        self.best_route = None
        self.best_distance = float('inf')

    def initialize_pheromone_trails(self):
        pheromone_trails = []
        for i in range(self.num_cities):
            pheromone_trails.append([1.0 for _ in range(self.num_cities)])
        return pheromone_trails

    def compute_route_distance(self, route):
        distance = 0
        for i in range(len(route) - 1):
            distance += self.distance_matrix[route[i]][route[i + 1]]
        distance += self.distance_matrix[route[-1]][route[0]]
        return distance

    def run(self):
        for _ in range(self.num_ants):
            route = []
            current_city = random.randint(0, self.num_cities - 1)
            route.append(current_city)
            for _ in range(self.num_cities - 1):
                next_city = self.select_next_city(current_city, route)
                route.append(next_city)
                current_city = next_city
            distance = self.compute_route_distance(route)
            self.update_pheromone_trails(route, distance)
            if distance < self.best_distance:
                self.best_distance = distance
                self.best_route = route
        return self.best_route, self.best_distance

    def select_next_city(self, current_city, route):
        total = 0
        probabilities = [0.0 for _ in range(self.num_cities)]
        for i in range(self.num_cities):
            if i not in route:
                total += self.pheromone_trails[current_city][i] * (1 / self.distance_matrix[current_city][i])
                probabilities[i] = self.pheromone_trails[current_city][i] * (1 / self.distance_matrix[current_city][i])
        probabilities[current_city] = 0
        random_value = random.random() * total
        cumulative_probability = 0
        for i, probability in enumerate(probabilities):
            cumulative_probability += probability
            if cumulative_probability >= random_value:
                return i

    def update_pheromone_trails(self, route, distance):
        for i in range(len(route) - 1):
            self.pheromone_trails[route[i]][route[i + 1]] += 1 / distance
        self.pheromone_trails[route[-1]][route[0]] += 1 / distance

if __name__ == "__main__":
    # Example distance matrix for 4 cities
    distance_matrix = [
        [0, 2, 9, 10],
        [1, 0, 6, 4],
        [15, 7, 0, 8],
        [6, 3, 12, 0]
    ]

    num_ants = 10
    num_cities = 4
    colony = AntColony(num_ants, num_cities, distance_matrix)
    best_route, best_distance = colony.run()
    print("Best route:", best_route)
    print("Best distance:", best_distance)
    
    
    
