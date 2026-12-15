def calculate_sums(*args):
    positive_sum = 0
    negative_sum = 0
    for number in args:
        if number > 0:
            positive_sum += number
        else:
            negative_sum += number
    print(negative_sum)
    print(positive_sum)
    if abs(negative_sum) > positive_sum:
        print("The negatives are stronger than the positives")
    elif abs(negative_sum) < positive_sum:
        print("The positives are stronger than the negatives")

def main():
    int_list = list(map(int, input().split()))
    calculate_sums(*int_list)

main()