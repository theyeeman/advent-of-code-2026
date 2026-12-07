import time

waypoint_pattern = ['r', 'o', 'y', 'g', 'b', 'v']


def modify_program(program):
    '''
    We should group all colours together, then place them in reverse order of waypoint_pattern
    to get the maximum robot distance. The exception is that we want all r's first since the
    robot always starts on r.
    '''

    freq_dict = {}

    for waypoint in program:
        freq_dict.setdefault(waypoint, 0)
        freq_dict[waypoint] += 1

    longest_waypoint_pattern = ['r'] + waypoint_pattern[-1:0:-1]

    modified_program = 'r' # Robot always start at r
    freq_dict['r'] -= 1

    for next_waypoint_target in longest_waypoint_pattern:
        modified_program += next_waypoint_target * freq_dict.get(next_waypoint_target, 0)

    return modified_program


def main():
    inputs = standard_func.get_input_as_str('input.txt')
    # inputs = standard_func.get_input_as_str('test.txt')
    
    program = modify_program(inputs[0])

    distance = 0
    curr_position = 'r'

    for target in program:
        prev_distance = distance

        while target != curr_position or prev_distance == distance:
            distance += 1
            curr_position = waypoint_pattern[distance % 6]

    print(distance)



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
