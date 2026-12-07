import time


def main():
    inputs = standard_func.get_input_as_int('input.txt')
    # inputs = standard_func.get_input_as_int('test.txt')
    
    freq_dict = {}

    for num in inputs:
        freq_dict.setdefault(num, 0)
        freq_dict[num] += 1

    top_3 = sorted(freq_dict, key=freq_dict.get, reverse=True)[:3]

    print(top_3[0] * top_3[1] * top_3[2])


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
