import time

TREE = '#'
EMPTY = '.'


def is_tree_square(grid, x, y, length, rotation_step):
    if length == 0 or x + length >= len(grid) or x + rotation_step >= len(grid) or x + length + rotation_step >= len(grid) or y + length >= len(grid) or y - rotation_step < 0:
        return False

    is_square = grid[x][y] == TREE and grid[x + rotation_step][y + length] == TREE \
        and grid[x + length][y - rotation_step] == TREE and grid[x + length + rotation_step][y + length - rotation_step] == TREE

    if is_square: # leaving this print statement in because it is kind of cool to see when a square is detected
        print(f"x: {x}, y: {y}, length: {length}, rotation_step: {rotation_step}, is_square: {is_square}")

    return is_square


def main():
    inputs = standard_func.get_input_as_str('input.txt')
    # inputs = standard_func.get_input_as_str('test.txt')

    square_count = 0
    grid_length = len(inputs)

    for x in range(grid_length):
        for y in range(grid_length):
            for length in range(grid_length):
                for rotation_step in range(grid_length):
                    if is_tree_square(inputs, x, y, length, rotation_step):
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
