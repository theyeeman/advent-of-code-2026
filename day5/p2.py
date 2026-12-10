import time

DISPLAY_LENGTH_LIMIT = 4

def convert_to_instrution_list(input_str):
    stripped = input_str.replace('[', '').replace(']', '')

    return stripped.split(' ')


def apply_instruction(number_str, instruction):
    if '*' in instruction:
        return apply_multiply(number_str, instruction[1:])

    if '/' in instruction:
        return apply_divide(number_str, instruction[1:])

    if '->' in instruction:
        return apply_replace(number_str, instruction[:1], instruction[3:])

    if instruction == 'oct':
        return apply_octal(number_str)

    if instruction == 'bksp':
        return apply_backspace(number_str)

    return apply_digit(number_str, instruction)


def apply_digit(number_str, val):
    if len(number_str + val) > DISPLAY_LENGTH_LIMIT:
            return number_str

    if number_str == '0':
        return val
    
    return number_str + val


def apply_multiply(number_str, val):
    if len(str(int(number_str) * int(val))) > DISPLAY_LENGTH_LIMIT:
        return number_str

    return str(int(number_str) * int(val))


def apply_divide(number_str, val):
    if len(str(int(int(number_str) / int(val)))) > DISPLAY_LENGTH_LIMIT:
        return number_str

    return str(int(int(number_str) / int(val)))


def apply_replace(number_str, from_val, to_val):
    if len(number_str.replace(from_val, to_val)) > DISPLAY_LENGTH_LIMIT:
        return number_str

    return number_str.replace(from_val, to_val)


def apply_octal(number_str):
    if len(str(oct(int(number_str)))[2:]) > DISPLAY_LENGTH_LIMIT:
        return number_str

    return str(oct(int(number_str)))[2:]


def apply_backspace(number_str):
    if len(number_str[:-1]) > DISPLAY_LENGTH_LIMIT:
        return number_str

    if number_str == '0':
        return '0'

    elif len(number_str) == 1:
        return '0'

    else:
        return number_str[:-1]


def main():
    inputs = standard_func.get_input_as_str('input.txt')
    # inputs = standard_func.get_input_as_str('test.txt')

    instructions = convert_to_instrution_list(inputs[0])
    unique_numbers = set()

    number_queue = [] # Technically this is actually a stack but it still works here because I have a set which keeps track of visited numbers
    number_queue.append('0')

    while number_queue:
        print(len(number_queue))
        curr_number = number_queue.pop()
        unique_numbers.add(curr_number)

        for instruction in instructions:
            next_number = apply_instruction(curr_number, instruction)

            if next_number not in unique_numbers:
                number_queue.append(next_number)
                unique_numbers.add(next_number)

    print(sum([int(x) for x in list(unique_numbers)]))
    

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
