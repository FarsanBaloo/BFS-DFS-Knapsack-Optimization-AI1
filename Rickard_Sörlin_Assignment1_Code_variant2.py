import time
from collections import deque


class Node:
    # represents the items/knapsack state for the search space
    def __init__(self, weight, benefit, level, choosen_items):
        self.weight = weight
        self.benefit = benefit
        self.level = level
        self.choosen_items = choosen_items


def knapsack_bfs(weights, benefits, max_weight):
    ''' Solves the knapsack 01 problem with a Breadth first search '''
    items = len(weights)
    queue = deque()
    choosen_items = [0]*items
    # The inital state represent the "empty knapsack"
    knapsack = Node(0, 0, 0, choosen_items)
    queue.append(knapsack)
    count = 0

    while queue:
        currentNode = queue.popleft()
        count += 1
        level = currentNode.level

        # Update the knapsack if a bether solution is found in the search space
        if currentNode.benefit > knapsack.benefit:
            knapsack = currentNode

        # Are we at the shallowest level of the imaginary tree else move on and keep create children/items to consider
        if level == items:
            continue

        # Check the Constrains to limit the search space
        if currentNode.weight + weights[level] <= max_weight:
            # Create a child node that will represent the item in search space
            childrenNode = Node(currentNode.weight + weights[level], currentNode.benefit + benefits[level], level + 1,
                                currentNode.choosen_items.copy())
            # Store choosen item in a list where 1 for taken and 0 for not taken
            childrenNode.choosen_items[level] = 1
            queue.append(childrenNode)
        # Create a child node that will represent the item not choosen 0

        childrenNode = Node(currentNode.weight, currentNode.benefit, level + 1,currentNode.choosen_items.copy())
        queue.append(childrenNode)

    return knapsack.benefit, knapsack.weight, knapsack.choosen_items, count


def knapsack_dfs(weights, benefits, max_weight):
    ''' Solves the knapsack 01 problem with a Depth first search '''
    items = len(weights)
    stack = []
    choosen_items = [0]*items
    # The inital state represent the "empty knapsack"
    knapsack = Node(0, 0, 0, choosen_items)
    stack.append(knapsack)
    while stack:
        currentNode = stack.pop()
        level = currentNode.level

        # Update the knapsack if a bether solution is found in the search space
        if currentNode.benefit > knapsack.benefit:
            knapsack = currentNode

        # Are we at the shallowest level of the imaginary tree else move on and keep create children/items to consider
        if level == items:
            continue

        # Check the Constrains to limit the search space
        if currentNode.weight + weights[level] <= max_weight:
            # Create a child node that will represent the item in the search space
            childrenNode = Node(currentNode.weight + weights[level], currentNode.benefit + benefits[level], level + 1,
                                currentNode.choosen_items.copy())
            # Store choosen item in a list where 1 for taken and 0 for not taken
            childrenNode.choosen_items[level] = 1
            stack.append(childrenNode)

        childrenNode = Node(currentNode.weight, currentNode.benefit, level + 1, currentNode.choosen_items.copy())
        stack.append(childrenNode)

    return knapsack.benefit, knapsack.weight, knapsack.choosen_items, count


def readfile():
    ''' reads the file and returns the the items properties benifits, weight and maxweight '''
    with open('1.txt', 'r') as f:
        lines = f.readlines()
        maxweight = int(lines[4].strip('MAXIMUM WEIGHT: '))
        benifits = []
        weights = []
        for line in lines[7:18]:
            item = line.split()
            benifits.append(int(item[1]))
            weights.append(int(item[2]))
        return benifits, weights, maxweight


if __name__ == "__main__":
    benefits, weights, maxweight = readfile()
    starttime = time.time()
    totalbenefit, totalweight, choosen_items, count = knapsack_bfs(weights, benefits, maxweight)
    stoptime = time.time()
    print("=============================================")
    print("Breadth first search:")
    print("=====================")
    print(f'Benifit in the bag: {totalbenefit}')
    print(f'Weight in the bag: {totalweight} kg')
    print("Items choosen in the bag: ", choosen_items)
    print(f'Time to solve: {stoptime - starttime:.3f}  seconds')

    print("=============================================")

    starttime = time.time()
    totalbenefit, totalweight, choosen_items, count = knapsack_dfs(weights, benefits, maxweight)
    stoptime = time.time()
    print("Deep first search:")
    print("=====================")
    print(f'Benifit in the bag: {totalbenefit}')
    print(f'Weight in the bag: {totalweight} kg')
    print("Items choosen in the bag: ", choosen_items)
    print(f'Time to solve: {stoptime - starttime:.3f}  seconds')
    print("=============================================")


