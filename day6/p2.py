import time


def extract_light_start_end(light):
    return light.split('-')[0], light.split('-')[1].split(',')


def build_graph(inputs):
    graph = {}

    for light in inputs:
        start, end = extract_light_start_end(light)
        graph.setdefault(start, [])
        graph[start] += end

        for e in end:
            graph.setdefault(e, [])
            graph[e].append(start)

    return graph


# def is_corner(graph, light):
#     return len(graph[light]) == 2


# def is_edge(graph, light):
#     return len(graph(light)) == 3


# def is_middle(graph, light):
#     return len(graph(light)) == 4


# def find_corner_lights(graph):
#     corner_lights = []

#     for k, v in graph.items():
#         if len(v) == 2:
#             corner_lights.append(k)

#     return corner_lights


# def get_distance_dict_from_light(graph, light):
#     # gets the distance from one light to all other lights in the graph
#     # should look something like: {light_id: distance, light_id: distance, ...}

#     d = {}
#     q = [(light, 0)] # light, distance

#     while q:
#         curr_light, distance = q.pop(0) # Must use as a queue or else distances will be too long

#         d.setdefault(curr_light, distance) # This line is technically only needed once outside the while loop to capture the starting queue. The line on 61 renders this line useless after the first while loop iteration

#         next_lights = graph[curr_light]

#         for next_light in next_lights:
#             if next_light not in d:
#                 d.setdefault(next_light, distance + 1) # We need to add the next light to the dict or else the queue grows infinitely because the same light can be added to queue multiple times before its first occurence is processed
#                 q.append((next_light, distance + 1))

#     return d


# def get_num_furthest_lights_same_distance(distances):
#     max_distance = max(distances.values())

#     return list(distances.values()).count(max_distance)


# def generate_manhattan_distance_points_set(x, y, distance):
#     manhattan_distance_points = set()

#     for x_move in range(distance + 1):
#         y_move = distance - x_move
#         manhattan_distance_points.add((x + x_move, y + y_move))
#         manhattan_distance_points.add((x + x_move, y - y_move))
#         manhattan_distance_points.add((x - x_move, y + y_move))
#         manhattan_distance_points.add((x - x_move, y - y_move))

#     return manhattan_distance_points


def filter_unique_square_cycles(square_cycles):
    # square_cycles contains cycles that go both clockwise and counter-clockwise, so we dedupe these cycles
    # square_cycle_sets = [set(cycle) for cycle in square_cycles]

    square_cycle_dict = {}
    

    for cycle in square_cycles:
        if set(cycle) in square_cycle_dict.values():
            continue

        square_cycle_dict[tuple(cycle)] = set(cycle)
        
    return [list(cycle) for cycle in square_cycle_dict.keys()]


def find_square_cycle_at_light(graph, light):
    SQUARE_CYCLE_LENGTH = 4
    square_cycles = []
    queue = [(light, [light], set())] # (starting light id, visited history, seen)

    while queue:
        # print(f"queue: {queue}")
        curr_light, history, seen = queue.pop(0)
        seen = seen.copy() # need a new reference to seen set on each loop or else it is shared between all loops

        seen.add(curr_light)

        next_lights = graph[curr_light]

        # print(f'curr_light: {curr_light}, history: {history}, seen: {seen} next_lights: {next_lights}')

        for next_light in next_lights:
            if len(history) < SQUARE_CYCLE_LENGTH and next_light not in seen:
                # print(f"ADD next_light {next_light} to queue")
                # seen.add(next_light)
                queue.append((next_light, history + [next_light], seen))
            elif next_light == light and len(history) >= SQUARE_CYCLE_LENGTH:
                # print(f"found history: {history}")
                square_cycles.append(history)
            else:
                pass
                # print(f"SKIP next_light {next_light}")

    return [shift_cycle_to_starting_light(cycle, light) for cycle in filter_unique_square_cycles(square_cycles)]


def shift_cycle_to_starting_light(cycle, starting_light):
    if starting_light not in cycle:
        print("ERROR: starting_light not in cycle")
        return

    while cycle[0] != starting_light:
        first = cycle.pop(0)
        cycle.append(first)

    return cycle


def compute_coordinates_for_light(light_to_coordinates, square_cycle):
    INITIAL_COORDINATES = [(0, 0), (1, 0), (1, 1), (0, 1)]

    if not light_to_coordinates: # Initialization of dict
        for i in range(len(square_cycle)):
            light = square_cycle[i]
            coordinate = INITIAL_COORDINATES[i]
            light_to_coordinates[light] = coordinate
        
        return

    lights_already_coordinated = []

    for light in square_cycle:
        if light in light_to_coordinates:
            lights_already_coordinated.append(light)

    if len(lights_already_coordinated) == 1:
        existing_corner_light = lights_already_coordinated[0]
        existing_corner_light_coordinate = light_to_coordinates[existing_corner_light]

        shift_cycle_to_starting_light(square_cycle, existing_corner_light)

        light_to_coordinates[square_cycle[1]] = (existing_corner_light_coordinate[0] + 1, existing_corner_light_coordinate[1])
        light_to_coordinates[square_cycle[2]] = (existing_corner_light_coordinate[0] + 1, existing_corner_light_coordinate[1] + 1) # This is the next corner
        light_to_coordinates[square_cycle[3]] = (existing_corner_light_coordinate[0], existing_corner_light_coordinate[1] + 1)
    
    # elif len(lights_already_coordinated) == 2:
    #     print("len 2")
    #     existing_light_1 = lights_already_coordinated[0]
    #     existing_light_2 = lights_already_coordinated[1]
    #     existing_light_coordinate_1 = light_to_coordinates[existing_light_1]
    #     existing_light_coordinate_2 = light_to_coordinates[existing_light_2]

    #     coordinate_diff = (abs(existing_light_coordinate_1[0] - existing_light_coordinate_2[0]), abs(existing_light_coordinate_1[1] - existing_light_coordinate_2[1]))

    #     if coordinate_diff == (0, 1): # cycle is to the right
    #         if existing_light_coordinate_1[1] < existing_light_coordinate_2[1]:
    #             top_left_light = existing_light_1
    #         else:
    #             top_left_light = existing_light_2

    #         cycle = shift_cycle_to_starting_light(square_cycle, top_left_light)
    #         light_to_coordinates[cycle[1]] = (light_to_coordinates[top_left_light][0] + 1, light_to_coordinates[top_left_light][1])
    #         light_to_coordinates[cycle[2]] = (light_to_coordinates[top_left_light][0] + 1, light_to_coordinates[top_left_light][1] + 1)

    #     if coordinate_diff == (1, 0): # cycle is to the bottom
    #         if existing_light_coordinate_1[0] < existing_light_coordinate_2[0]:
    #             top_left_light = existing_light_1
    #         else:
    #             top_left_light = existing_light_2

    #         cycle = shift_cycle_to_starting_light(square_cycle, top_left_light)
    #         light_to_coordinates[cycle[2]] = (light_to_coordinates[top_left_light][0] + 1, light_to_coordinates[top_left_light][1] + 1)
    #         light_to_coordinates[cycle[3]] = (light_to_coordinates[top_left_light][0], light_to_coordinates[top_left_light][1] + 1)
        

    # elif len(lights_already_coordinated) == 4:
    #     print("Overlapping square, skipping...")
    #     return
    
    # else:
    #     print("ERROR: no lights in square cycle coordinated. This should not be a possible state")



def main():
    # inputs = standard_func.get_input_as_str('input.txt')
    inputs = standard_func.get_input_as_str('test.txt')
    
    graph = build_graph(inputs)
    # print(f"graph: {graph}")

    STARTING_LIGHT = '4'
    light_to_coordinates = {}

    cycles = find_square_cycle_at_light(graph, STARTING_LIGHT)
    cycle = cycles[0]
    compute_coordinates_for_light(light_to_coordinates, cycle)

    prev_length_coordinates = 0
    next_length_coordinates = len(light_to_coordinates)

    while prev_length_coordinates != next_length_coordinates:
        prev_length_coordinates = next_length_coordinates
        diagonal_light = cycle[2]
        cycles = find_square_cycle_at_light(graph, diagonal_light)

        for cycle in cycles:
            print(f"cycle: {cycle}")
            print(light_to_coordinates)
            compute_coordinates_for_light(light_to_coordinates, cycle)
            print(light_to_coordinates)

        next_length_coordinates = len(light_to_coordinates)

    # light_2026_distances = get_distance_dict_from_light(graph, '2026')
    # light_2026_distances = get_distance_dict_from_light(graph, '7')

    # print('distance from 1', light_2026_distances['1'])
    # print('distance from 2', light_2026_distances['2'])
    # print('distance from 3', light_2026_distances['3'])

    # list_1_manhattan_distance_points_set = generate_manhattan_distance_points_set(47, 30, light_2026_distances['1'])
    # list_2_manhattan_distance_points_set = generate_manhattan_distance_points_set(29, 59, light_2026_distances['2'])
    # list_3_manhattan_distance_points_set = generate_manhattan_distance_points_set(56, 35, light_2026_distances['3'])

    # list_1_manhattan_distance_points_set = generate_manhattan_distance_points_set(11, 20, light_2026_distances['1'])
    # list_2_manhattan_distance_points_set = generate_manhattan_distance_points_set(10, 22, light_2026_distances['2'])
    # list_3_manhattan_distance_points_set = generate_manhattan_distance_points_set(12, 20, light_2026_distances['3'])

    # print(list_1_manhattan_distance_points_set.intersection(list_2_manhattan_distance_points_set).intersection(list_3_manhattan_distance_points_set))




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
