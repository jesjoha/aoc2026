with open("input.txt", "r") as f:
    program = f.readline()

#program = 'roygbvroygbvroygbv'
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

# part 2

def count_waypoints() -> int:
    # dict that has initial value -1 since the distance will be at most 5 when jumping to a different color waypoint.
    # jumps occur once so this normalizes the distance per color. 
    waypoint_count = {
        'r': -1,
        'v': -1,
        'b': -1,
        'g': -1,
        'y': -1,
        'o': -1
    }
    for waypoint in program:
        match waypoint:
            case 'r':
               waypoint_count['r'] += 6
            case 'v':
                waypoint_count['v'] += 6
            case 'b':
                waypoint_count['b'] += 6
            case 'g':
                waypoint_count['g'] += 6
            case 'y':
                waypoint_count['y'] += 6
            case 'o':
                waypoint_count['o'] += 6
            case _:
                print("unrecognized waypoint...")

    print(waypoint_count)
    distance = calc_distance(waypoint_count)
    return distance

def calc_distance(waypoint_count: dict) -> int:
    distance = 1
    keys = list(waypoint_count.keys())
    empty_idx = len(keys)
    for idx in range(0, len(keys)):
        distance += waypoint_count.get(keys[idx])
        if waypoint_count.get(keys[idx]) != -1:
            empty_idx = len(keys)
        else:
            if empty_idx == len(keys):
                empty_idx = idx

    if empty_idx < len(keys):
        empty_end = len(keys[empty_idx:len(keys)])
        distance += empty_end
        
    
    return distance

distance2 = count_waypoints()
print("part2 :", distance2)
        