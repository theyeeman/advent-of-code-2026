import time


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
    if number_str == '0':
        return val
    
    return number_str + val


def apply_multiply(number_str, val):
    return str(int(number_str) * int(val))


def apply_divide(number_str, val):
    return str(int(int(number_str) / int(val)))


def apply_replace(number_str, from_val, to_val):
    return number_str.replace(from_val, to_val)


def apply_octal(number_str):
    return str(oct(int(number_str)))[2:]


def apply_backspace(number_str):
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
    unique_numbers.add('0')

    for i in range(len(instructions)):
        instruction_1 = instructions[i]
        
        number = '0'
        number = apply_instruction(number, instruction_1)
        unique_numbers.add(number)

        for j in range(len(instructions)):
            instruction_2 = instructions[j]
            
            number = '0'
            number = apply_instruction(number, instruction_1)
            number = apply_instruction(number, instruction_2)
            unique_numbers.add(number)

            for k in range(len(instructions)):
                instruction_3 = instructions[k]
                
                number = '0'
                number = apply_instruction(number, instruction_1)
                number = apply_instruction(number, instruction_2)
                number = apply_instruction(number, instruction_3)
                unique_numbers.add(number)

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
