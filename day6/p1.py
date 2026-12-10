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


def get_distance_dict_from_light(graph, light):
    # gets the distance from one light to all other lights in the graph
    # should look something like: {light_id: distance, light_id: distance, ...}

    d = {}
    q = [(light, 0)] # light, distance

    while q:
        curr_light, distance = q.pop(0) # Must use as a queue or else distances will be too long

        d.setdefault(curr_light, distance) # This line is technically only needed once outside the while loop to capture the starting queue. The line on 61 renders this line useless after the first while loop iteration

        next_lights = graph[curr_light]

        for next_light in next_lights:
            if next_light not in d:
                d.setdefault(next_light, distance + 1) # We need to add the next light to the dict or else the queue grows infinitely because the same light can be added to queue multiple times before its first occurence is processed
                q.append((next_light, distance + 1))

    return d


def get_num_furthest_lights_same_distance(distances):
    max_distance = max(distances.values())

    return list(distances.values()).count(max_distance)


def main():
    inputs = standard_func.get_input_as_str('input.txt')
    # inputs = standard_func.get_input_as_str('test.txt')
    
    graph = build_graph(inputs)

    for light in graph.keys():
        num_max_distance_lights = get_num_furthest_lights_same_distance(get_distance_dict_from_light(graph, light))

        if num_max_distance_lights == 4:
            print(light)
            return

    print("No solution found")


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
