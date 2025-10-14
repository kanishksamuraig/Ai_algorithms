import random
import math

# ---------- Utility / Representation ----------
# Chromosome: list of length N, permutation of 0..N-1
# index = row, value = column (one queen per row, unique columns)

def create_chromosome(N):
    """Random permutation chromosome."""
    perm = list(range(N))
    random.shuffle(perm)
    return perm

def population_init(pop_size, N):
    return [create_chromosome(N) for _ in range(pop_size)]

# ---------- Fitness ----------
def count_conflicts(chrom):
    """Count diagonal conflicts (each pair counted once)."""
    N = len(chrom)
    conflicts = 0
    for i in range(N):
        for j in range(i + 1, N):
            if abs(i - j) == abs(chrom[i] - chrom[j]):  # same diagonal
                conflicts += 1
    return conflicts

def fitness(chrom):
    """Higher fitness is better. Max pairs = N*(N-1)/2 (when no conflicts fitness = max_pairs)."""
    N = len(chrom)
    max_pairs = N * (N - 1) // 2
    conflicts = count_conflicts(chrom)
    return max_pairs - conflicts

# ---------- Selection ----------
def tournament_selection(pop, k=3):
    """Tournament selection: pick k and return the best."""
    contestants = random.sample(pop, k)
    contestants.sort(key=lambda c: fitness(c), reverse=True)
    return contestants[0] 

# ---------- Crossover ----------
def ordered_crossover(parent1, parent2):
    """
    Ordered crossover (OX) for permutations.
    1) take a slice from parent1
    2) fill remaining positions from parent2 in order
    """
    N = len(parent1)
    a, b = sorted(random.sample(range(N), 2))
    child = [-1] * N
    # copy slice from parent1
    child[a:b+1] = parent1[a:b+1]
    # fill remaining from parent2
    fill_pos = (b + 1) % N
    p2_idx = (b + 1) % N
    while -1 in child:
        val = parent2[p2_idx]
        if val not in child:
            child[fill_pos] = val
            fill_pos = (fill_pos + 1) % N
        p2_idx = (p2_idx + 1) % N
    return child

# ---------- Mutation ----------
def swap_mutation(chrom, mutation_rate=0.1):
    """Swap two positions with probability mutation_rate (per chromosome)."""
    if random.random() < mutation_rate:
        a, b = random.sample(range(len(chrom)), 2)
        chrom[a], chrom[b] = chrom[b], chrom[a]

# ---------- GA Main Loop ----------
def genetic_algorithm_nqueens(N,
                              pop_size=100,
                              generations=1000,
                              crossover_rate=0.9,
                              mutation_rate=0.2,
                              tournament_k=3,
                              verbose=True):
    pop = population_init(pop_size, N)
    max_pairs = N * (N - 1) // 2

    for gen in range(1, generations + 1):
        # Evaluate best of population
        pop_fitness = [(fitness(ch), ch) for ch in pop]
        pop_fitness.sort(reverse=True, key=lambda x: x[0])
        best_fit, best_chrom = pop_fitness[0]
        best_conflicts = max_pairs - best_fit

        if verbose and gen % 10 == 0:
            print(f"Gen {gen:4d} | Best fitness: {best_fit} | Conflicts: {best_conflicts}")

        # Check for solution
        if best_conflicts == 0:
            if verbose:
                print(f"Solution found at generation {gen}!")
            return best_chrom, gen

        # Create new population
        new_pop = []
        # Elitism: carry best chromosome to next generation
        elite_count = max(1, pop_size // 20)  # keep top 5%
        elites = [ch for (_, ch) in pop_fitness[:elite_count]]
        new_pop.extend(elites)

        # Fill rest of population
        while len(new_pop) < pop_size:
            # Selection
            parent1 = tournament_selection(pop, k=tournament_k)
            parent2 = tournament_selection(pop, k=tournament_k)
            # Crossover
            if random.random() < crossover_rate:
                child1 = ordered_crossover(parent1, parent2)
                child2 = ordered_crossover(parent2, parent1)
            else:
                child1 = parent1.copy()
                child2 = parent2.copy()
            # Mutation
            swap_mutation(child1, mutation_rate)
            swap_mutation(child2, mutation_rate)
            new_pop.append(child1)
            if len(new_pop) < pop_size:
                new_pop.append(child2)

        pop = new_pop

    # no exact solution found
    pop_fitness = [(fitness(ch), ch) for ch in pop]
    pop_fitness.sort(reverse=True, key=lambda x: x[0])
    best_fit, best_chrom = pop_fitness[0]
    best_conflicts = max_pairs - best_fit
    if verbose:
        print("No perfect solution found.")
        print(f"Best found conflicts: {best_conflicts} (fitness {best_fit})")
    return best_chrom, None

# ---------- Helper to print board ----------
def print_board_from_chrom(chrom):
    N = len(chrom)
    for r in range(N):
        row = ['.'] * N
        row[chrom[r]] = 'Q'
        print(" ".join(row))
    print()

# ---------- Example usage ----------
if __name__ == "__main__":
    random.seed(42)

    N = 8
    solution, gen = genetic_algorithm_nqueens(
        N,
        pop_size=200,
        generations=2000,
        crossover_rate=0.9,
        mutation_rate=0.3,
        tournament_k=5,
        verbose=True
    )

    if solution:
        print("Solution (row -> column):", solution)
        print_board_from_chrom(solution)
        if gen:
            print("Found at generation:", gen)
    else:
        print("Best attempt (no exact solution).")
        print("Board:")
        print_board_from_chrom(solution)
