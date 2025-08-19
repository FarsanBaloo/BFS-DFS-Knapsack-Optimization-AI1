import time
from collections import deque


def readthefile():
    ''' reads the file and returns the the items properties benifits, weight and maxweight '''
    with open('Assignment 1 knapsack.txt', 'r') as f:
        lines = f.readlines()
        maxweight = int(lines[4].strip('MAXIMUM WEIGHT: '))
        benifits = []
        weights = []
        for line in lines[7:18]:
            item = line.split()
            benifits.append(int(item[1]))
            weights.append(int(item[2]))
        return benifits, weights, maxweight


class Node:
    # will represents the diffrent states
    def __init__(self, weight, benefit, level, choosen_items):
        self.weight = weight
        self.benefit = benefit
        self.level = level
        self.choosen_items = choosen_items


def bfs(weights, benefits, max_weight):
    ''' Function solves the knapsack 01 problem using Breadth First Search '''

    items = len(weights)
    queue = deque()
    choosen_items = [0]*items

    # The inital state the "empty knapsack"
    knapsack = Node(0, 0, 0, choosen_items)
    queue.append(knapsack)
    count = 0

    while queue:
        currentNode = queue.popleft()
        count += 1

        # At each level only consider next item in imaganiary tree
        for i in range(currentNode.level, items):
            childrenNode = Node(currentNode.weight + weights[i], currentNode.benefit + benefits[i],
                                i+1, currentNode.choosen_items.copy())
            # Check the Constrains to limit the search space
            if childrenNode.weight <= max_weight:
                # check if the sum of benefit can be "maximized"
                if childrenNode.benefit > knapsack.benefit:
                    # put the the item "best sow far" in the knapsack
                    knapsack = childrenNode
                # add the item to a list to keep track of wich items is choosen
                childrenNode.choosen_items[i] = 1
                queue.append(childrenNode)
            else:
                # if the next item is to heavy dont choose the item to put in the bag
                childrenNode= Node(currentNode.weight, currentNode.benefit, i+1, currentNode.choosen_items.copy())
                queue.append(childrenNode)
    return knapsack.benefit, knapsack.weight, knapsack.choosen_items, count


def dfs(weights, benefits, max_weight):
    ''' Function solves the knapsack 01 problem using Depth First Search '''

    items = len(weights)
    stack = []
    choosen_items = [0]*items

    # Represents the inital state "empty knapsack"
    knapsack = Node(0, 0, 0, choosen_items)
    stack.append(knapsack)
    count = 0

    while stack:
        currentNode = stack.pop()
        count += 1

        # for next level only consider the next item in imaganiary tree
        for i in range(currentNode.level, items):
            childrenNode = Node(currentNode.weight + weights[i], currentNode.benefit + benefits[i],
                                i+1, currentNode.choosen_items.copy())
            # Check the Constrains to limit the search space
            if childrenNode.weight <= max_weight:
                # check if the sum of benefit can be "maximized"
                if childrenNode.benefit > knapsack.benefit:
                    # put the the item "best sow far" in the knapsack
                    knapsack = childrenNode
                # add the item to a list to keep track of wich items is choosen
                childrenNode.choosen_items[i] = 1
                stack.append(childrenNode)
            else:
                # if the next item is to heavy dont choose the item to put in the bag
                childrenNode= Node(currentNode.weight, currentNode.benefit, i+1, currentNode.choosen_items.copy())
                stack.append(childrenNode)
    return knapsack.benefit, knapsack.weight, knapsack.choosen_items, count


if __name__ == "__main__":
    benefits, weights, maxweight = readthefile()

    starttime = time.time()
    totalbenefit, totalweight, choosen_items, count = bfs(weights, benefits, maxweight)
    stoptime = time.time()

    print("=============================================")
    print("Breadth first search:")
    print("=====================")
    print(f'Benifit in the bag: {totalbenefit}')
    print(f'Weight in the bag: {totalweight} kg')
    print("Items choosen in the bag: ", choosen_items)
    print("Nodes visited in queue: ", count)
    print(f'Time to solve: {stoptime - starttime:.3f}  seconds')

    print("=============================================")

    starttime = time.time()
    totalbenefit, totalweight, choosen_items, count = dfs(weights, benefits, maxweight)
    stoptime = time.time()
    print("Deep first search:")
    print("=====================")
    print(f'Benifit in the bag: {totalbenefit}')
    print(f'Weight in the bag: {totalweight} kg')
    print("Items choosen in the bag: ", choosen_items)
    print("Nodes visited in queue: ", count)
    print(f'Time to solve: {stoptime - starttime:.3f}  seconds')
    print("=============================================")


