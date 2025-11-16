
# Hamming Distance
def hamming_distance(s1, s2):
    distance = 0
    for i in range(len(s1)):
        if s1[i] != s2[i]:
            distance += 1
    return distance

print(hamming_distance("abc", "acc"))  # should print 1

# Clean Master String
raw_lines = """Some say thy fault is youth, some wantonness;
Some say thy grace is youth and gentle sport;"""

master_string = raw_lines.lower()
master_string = master_string.replace("\n", "")
master_string = master_string.replace(" ", "")
master_string = master_string.replace(",", "")
master_string = master_string.replace(";", "")
master_string = master_string.replace(".", "")
master_string = master_string.replace("'", "")

print("Master string:", master_string)
print("Length:", len(master_string))

# Generate Random Strings
import random

N = 10
alphabet = "abcdefghijklmnopqrstuvwxyz"
string_length = len(master_string)

random_strings = []

for i in range(N):
    new_string = ""
    for j in range(string_length):
        new_string += random.choice(alphabet)
    random_strings.append(new_string)

for i in range(len(random_strings)):
    print(i + 1, random_strings[i])

# Select Best String
best_string = random_strings[0]
best_distance = hamming_distance(best_string, master_string)

for i in range(1, N):
    current_distance = hamming_distance(random_strings[i], master_string)
    if current_distance < best_distance:
        best_distance = current_distance
        best_string = random_strings[i]

print("Best starting string:", best_string)
print("Hamming distance from master:", best_distance)

# Evolve Over Generations
G = 50
p = 0.1
hamming_progress = []

for generation in range(G):
    offspring = []
    for i in range(N):
        child = ""
        for j in range(string_length):
            if random.random() < p:
                child += random.choice(alphabet)
            else:
                child += best_string[j]
        offspring.append(child)

    new_best = best_string
    new_best_distance = best_distance

    for i in range(N):
        d = hamming_distance(offspring[i], master_string)
        if d < new_best_distance:
            new_best = offspring[i]
            new_best_distance = d

    best_string = new_best
    best_distance = new_best_distance
    hamming_progress.append(best_distance)

    print("Generation", generation + 1, "Best Distance:", best_distance)
    if best_distance == 0:
        break

print("Final best string:", best_string)
print("Final distance:", best_distance)

# Plot Convergence
import matplotlib.pyplot as plt

plt.plot(hamming_progress)
plt.title("Hamming Distance Over Generations")
plt.xlabel("Generation")
plt.ylabel("Hamming Distance")
plt.grid(True)
plt.show()
