import math





def read_input(path_input):
    with open(path_input) as f:
        str_cargos = f.read()
    return str_cargos



def process_input(str_cargos: str) -> list:
    return str_cargos.strip().split("\n")


def find_three_most_common(arr_cargos: list) -> list:
    dict_cargo = {}
    for elem in arr_cargos:
        if elem in dict_cargo:
            dict_cargo[elem] += 1
        else:
            dict_cargo[elem] = 1
    breakpoint()



def main():
    #path_input = "input_short.txt"
    path_input = "input_long.txt"
    # input
    str_cargos = read_input(path_input)
    arr_cargos = process_input(str_cargos)

    # find three most common
    find_three_most_common(arr_cargos)



    # multiply


if __name__ == "__main__":
    main()






