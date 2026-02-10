result, position = 0, 50
for line in open("input.txt").readlines():
    move, offset = line[0], int(line[1:-1])

    result += abs(offset // 100)

    if move == "L":
        previous = position
        position -= offset
        if previous != 0 and position <= 0:
            result += 1
    else:
        previous = position
        position += offset
        if previous != 0 and position >= 100:
            result += 1

    position %= 100
print(f"The password is: {result}")
