import sys
lines = sys.stdin.read().strip().split('\n')

boxes = [tuple(map(int,line.split(','))) for line in lines]
connected_pairs = {}

#boxes.sort()
circuits = {}
circuit_id = [1]
connect_count = 0
def v(arr):
    while not isinstance(arr[0], int):
        arr = arr[0]
    return arr

# Divide and conquer
def min_distance_pair(boxes: list[tuple[int, int, int]], start: int, stop: int)\
    -> tuple[int | float, int | None, int | None]:
    """
        Returns distance, point1 index, and point2 index.
    """
    min_dist = float('inf')
    min_i = min_j = None
    for i in range(start, stop):
        for j in range(i + 1, stop):
            if j in connected_pairs.get(i, ()):
                continue
            dist_sq = sum((a - b) ** 2 for a, b in zip(boxes[i], boxes[j]))
            if dist_sq < min_dist:
                min_dist = dist_sq
                min_i, min_j = i, j
    return min_dist ** 0.5, min_i, min_j

while connect_count < len(boxes) - 1:
    d, i, j = min_distance_pair(boxes, 0, len(boxes))
    circuit_a = circuits.get(i)
    circuit_b = circuits.get(j)
    connected_pairs.setdefault(i, set()).add(j)
    if circuit_a is None and circuit_b is None:
        circuits[i] = circuits[j] = circuit_id
        circuit_id = [circuit_id[0] + 1]
        connect_count += 1
    elif circuit_a is None or circuit_b is None:
        circuits[i] = circuits[j] = circuit_a or circuit_b
        connect_count += 1
    else:
        v_a = v(circuits[i])
        v_b = v(circuits[j])
        if v_a != v_b:
            connect_count += 1
        v_a[0] = v_b[0] = [v_b[0]]
    # print(d, i, j, boxes[i], boxes[j])
    if connect_count % 100 == 0:
        print(connect_count)
print(connected_pairs)
print(list(sorted(len(a) for a in connected_pairs.values())))
print(i, j, boxes[i], boxes[j], boxes[i][0] * boxes[j][0])
counter = {}
for _, value in circuits.items():
    counter[v(value)[0]] = counter.get(v(value)[0], 0) + 1
l = [(val, k) for k, val in counter.items()]
l.sort()
print(l[-3:])
print(l[-3][0] * l[-2][0] * l[-1][0])
