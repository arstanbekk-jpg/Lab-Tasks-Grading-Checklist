def decide_trip(sunny, have_money):
    w_sunny = 1
    w_money = 4

    score = (sunny * w_sunny) + (have_money * w_money)

    if score >= 5:
        return 1
    else:
        return 0


print(decide_trip(1, 1))
