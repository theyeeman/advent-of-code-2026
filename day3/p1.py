import time

TREE = '#'
EMPTY = '.'


def is_tree_square(grid, x, y, length):
    if length <= 0 or x + length >= len(grid) or y + length >= len(grid):
        # print("Invalid length value")
        return False
    
    return grid[x][y] == TREE and grid[x + length][y] == TREE and grid[x][y + length] == TREE and grid[x + length][y + length] == TREE


def main():
    inputs = standard_func.get_input_as_str('input.txt')
    # inputs = standard_func.get_input_as_str('test.txt')

    square_count = 0
    
    for x in range(len(inputs)):
        for y in range(len(inputs[0])):
            for length in range(len(inputs)):
                if is_tree_square(inputs, x, y, length):
                    square_count += 1

    print(square_count)


# Boilerplate code below
class standard_func:
    def get_input_as_int(filename):
        with open(filename) as f:
            return list(map(lambda a : int(a), list((f.read()).split("\n"))))

    def get_input_as_str(filename):
        with open(filename) as f:
            return list((f.read()).split("\n"))

    def print_performance(start, end):
        print('Execution time (s):', round((end - start), 3))


if __name__ == "__main__":
    perf_counter_start = time.perf_counter()
    main()
    perf_counter_end = time.perf_counter()
    standard_func.print_performance(perf_counter_start, perf_counter_end)
