def neuron1(sunny, have_money):
    score = sunny * 3 + have_money * 4

    if score >= 5:
        return 1
    else:
        return 0


def neuron2(trip_result):
    if trip_result == 1:
        return 1
    else:
        return 0


result1 = neuron1(1, 1)
result2 = neuron2(result1)

print(result2)