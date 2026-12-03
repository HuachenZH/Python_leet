

def process_input(input_:str) -> str:
    input_ = input_.strip().lower()
    input_ = "r"+input_
    mapping = {"r":"0", "o":"1", "y":"2", "g":"3", "b":"4", "v":"5"}
    for k,v in mapping.items():
        input_ = input_.replace(k,v)
    return input_



def rearrange_input(processed_input:str) -> str:
    rearranged_input = ""
    for i in list("054321"):
        rearranged_input += i * processed_input.count(i)
    return rearranged_input



def calculate_distance(processed_input:str) -> int:
    distance = 0
    for i in range(len(processed_input)-1):
        start = int(processed_input[i])
        end = int(processed_input[i+1])
        if start == end:
            distance += 6
        elif start < end:
            distance += end - start
        elif start > end:
            distance += 6 - (start - end)
        else:
            raise ValueError("Error on start and end value")
    return distance





def main():
    #input_ = "obbvb"
    #input_ = "roygbv"
    #input_ = "vbgyor"
    #input_ = "vvvvvv"
    input_ = "vrvbvg" #33
    input_ = "rybryb" #32
    input_ = "roygbvroygbvroygbv" #103
    input_ = "groovyyoyo" #55
    with open("input.txt","r") as f:
        input_ = f.read()
    processed_input = process_input(input_)
    rearranged_input = rearrange_input(processed_input)
    distance = calculate_distance(rearranged_input)
    print(distance)



if __name__ == "__main__":
    main()
