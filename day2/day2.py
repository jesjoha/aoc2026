with open("input.txt", "r") as f:
    program = f.readline()

#program = 'roygbv'
waypoint_pattern = 'roygbv'
distance = 0
index = 1

for waypoint in program:
    while waypoint != waypoint_pattern[index]:
        index += 1
        if index >= len(waypoint_pattern):
            index = 0
        distance += 1
    index += 1
    if index >= len(waypoint_pattern):
        index = 0
    distance += 1


print(distance)