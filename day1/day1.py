with open('input.txt', 'r') as file:
    data = file.read().splitlines()
print(data)
ids = []
for number in data:
    ids.append(int(number))
print(ids)

def count_ids(ids: list) -> dict:
    id_count = {}
    for i in range(1, len(ids)):
        if ids[i] in id_count:
            id_count[ids[i]] += 1
        else:
            id_count[ids[i]] = 1
    return id_count

count_dict = count_ids(ids)
print(count_dict)

def top3_most_common_ids(count_dict: dict) -> list:
    sorted_count = {k: v for k, v in sorted(count_dict.items(), key=lambda item: item[1], reverse=True)}
    return list(sorted_count.keys())[:3]

top_3_ids = top3_most_common_ids(count_dict)
print(top_3_ids)

def multiply_top3_ids(top_3_ids: list) -> int:
    answer = 1
    for id in top_3_ids:
        answer *= id
    return answer

answer = multiply_top3_ids(top_3_ids)
print(answer)

# part 2

def top3_least_common_ids(count_dict: dict) -> list:
    sorted_count = {k: v for k, v in sorted(count_dict.items(), key=lambda item: item[1])}
    return list(sorted_count.keys())[:3]

least_common_ids = top3_least_common_ids(count_dict)
print(least_common_ids)

answer2 = multiply_top3_ids(least_common_ids)
print("Part 2:")
print(answer2)