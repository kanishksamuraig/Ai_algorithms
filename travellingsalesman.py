import random
import math

# --- Configuration ---
NUM_CITIES = 25
POPULATION_SIZE = 100
ELITISM_RATE = 0.1  # Percentage of the best routes to carry over to the next generation
MUTATION_RATE = 0.01 # Probability of a city swapping with another in a route
NUM_GENERATIONS = 500

class City:
    """Represents a city with x and y coordinates."""
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def distance_to(self, city):
        """Calculates the Euclidean distance to another city."""
        return math.sqrt((self.x - city.x)**2 + (self.y - city.y)**2)

    def __repr__(self):
        return f"({self.x}, {self.y})"

def create_route(city_list):
    """Creates a random route by shuffling the list of cities."""
    route = random.sample(city_list, len(city_list))
    return route

def create_initial_population(size, city_list):
    """Creates an initial population of random routes."""
    population = []
    for _ in range(size):
        population.append(create_route(city_list))
    return population

def calculate_route_distance(route):
    """Calculates the total distance of a route."""
    total_distance = 0
    for i in range(len(route)):
        from_city = route[i]
        to_city = route[i - 1] # Connect back to the start from the end
        total_distance += from_city.distance_to(to_city)
    return total_distance

def rank_routes(population):
    """Ranks routes in the population by fitness (shorter distance is better)."""
    # Using a dictionary to store distance for each route
    fitness_results = {i: calculate_route_distance(population[i]) for i in range(len(population))}
    
    # Sort the population index by distance (ascending)
    return sorted(fitness_results.keys(), key=lambda x: fitness_results[x])


def selection(ranked_population_indices, elite_size):
    """
    Selects parents for the next generation.
    Includes elitism and uses a simple fitness proportionate selection.
    """
    selected_parents = []
    
    # Elitism: carry over the best individuals to the next generation
    for i in range(elite_size):
        selected_parents.append(ranked_population_indices[i])
    
    # Use a probability distribution for selecting the rest
    # We will just randomly select from the top 50% for simplicity here.
    for _ in range(len(ranked_population_indices) - elite_size):
        pick = random.choice(ranked_population_indices[:len(ranked_population_indices)//2])
        selected_parents.append(pick)
        
    return selected_parents

def crossover(parent1, parent2):
    """
    Creates a child route using Ordered Crossover.
    """
    child = []
    child_part1 = []
    child_part2 = []
    
    gene_a = int(random.random() * len(parent1))
    gene_b = int(random.random() * len(parent1))
    
    start_gene = min(gene_a, gene_b)
    end_gene = max(gene_a, gene_b)

    for i in range(start_gene, end_gene):
        child_part1.append(parent1[i])
        
    child_part2 = [item for item in parent2 if item not in child_part1]

    child = child_part1 + child_part2
    return child

def mutate(route, mutation_rate):
    """
    Swaps two cities in a route with a given probability (mutation_rate).
    """
    for swapped in range(len(route)):
        if random.random() < mutation_rate:
            swap_with = int(random.random() * len(route))
            
            city1 = route[swapped]
            city2 = route[swap_with]
            
            route[swapped] = city2
            route[swap_with] = city1
    return route

def create_next_generation(current_population, elite_size, mutation_rate):
    """
    Orchestrates the creation of a new generation from the current one.
    """
    ranked_indices = rank_routes(current_population)
    selected_parent_indices = selection(ranked_indices, elite_size)
    
    next_population = []
    
    # Add the elite routes directly
    for i in range(elite_size):
        elite_index = ranked_indices[i]
        next_population.append(current_population[elite_index])
    
    # Create the rest of the population from children
    for i in range(len(selected_parent_indices) - elite_size):
        # Pick two random parents from the selection pool
        parent1_idx = random.choice(selected_parent_indices)
        parent2_idx = random.choice(selected_parent_indices)
        parent1 = current_population[parent1_idx]
        parent2 = current_population[parent2_idx]
        
        child = crossover(parent1, parent2)
        next_population.append(mutate(child, mutation_rate))
        
    return next_population


def genetic_algorithm(cities, pop_size, elite_size, mutation_rate, generations):
    """The main genetic algorithm function."""
    # Create initial population
    population = create_initial_population(pop_size, cities)
    
    initial_distance = calculate_route_distance(population[rank_routes(population)[0]])
    print(f"Initial best distance: {initial_distance:.2f}")

    for i in range(generations):
        population = create_next_generation(population, elite_size, mutation_rate)
        
        if (i % 50 == 0):
             best_route_index = rank_routes(population)[0]
             current_best_distance = calculate_route_distance(population[best_route_index])
             print(f"Generation {i}: Best distance = {current_best_distance:.2f}")

    final_best_route_index = rank_routes(population)[0]
    best_route = population[final_best_route_index]
    
    return best_route

# --- Main Execution ---
if __name__ == '__main__':
    # Create a list of random cities
    city_list = []
    for _ in range(NUM_CITIES):
        city_list.append(City(x=int(random.random() * 200), y=int(random.random() * 200)))

    # Run the algorithm
    elite_size = int(POPULATION_SIZE * ELITISM_RATE)
    best_route = genetic_algorithm(
        cities=city_list, 
        pop_size=POPULATION_SIZE, 
        elite_size=elite_size, 
        mutation_rate=MUTATION_RATE, 
        generations=NUM_GENERATIONS
    )

    # Print the final results to the console
    final_distance = calculate_route_distance(best_route)
    print(f"\nFinal best distance: {final_distance:.2f}")
    print("Best route found:")
    print(best_route)

