import time


def _extract_char_positions(barcode, position, length):
    extracted_chars = ''

    for i in range(position, len(barcode), length):
        extracted_chars += barcode[i]

    return extracted_chars


def get_chars_with_length(barcode, length):
    ret = []

    for position in range(0, length):
        ret.append(_extract_char_positions(barcode, position, length))

    return ret


def is_extracted_chars_conflict(extracted_chars):
    '''
    The extracted chars conflict if there are more than 1 colour defined (i.e. o??v is a conflict, r???r is not a conflict)
    '''

    defined_colours_set = set()

    for c in extracted_chars:
        if c == '?':
            continue
        else:
            defined_colours_set.add(c)

    return len(defined_colours_set) <= 1


def concatenate_barcodes(barcodes):
    concat = ''

    for barcode in barcodes:
        concat += barcode

    return concat


def main():
    inputs = standard_func.get_input_as_str('input.txt')
    # inputs = standard_func.get_input_as_str('test.txt')
    # Note: the tests for p1 and p2 are different!

    barcode = concatenate_barcodes(inputs)

    for instruction_length in range(1, len(barcode) + 1):
        extracted_chars = get_chars_with_length(barcode, instruction_length)
        if all([is_extracted_chars_conflict(chars) for chars in extracted_chars]):
            print(instruction_length)
            break

    print("Error: no value found")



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
