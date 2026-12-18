def generate_0_1_vectors(vector, idx):
    if idx == len(vector):
        print(*vector, sep="")
        return
    for number in range(2):
        vector[idx] = number
        generate_0_1_vectors(vector, idx + 1)


def run():
    number = int(input())
    vector = [0] * number
    idx = 0
    generate_0_1_vectors(vector, idx)


run()