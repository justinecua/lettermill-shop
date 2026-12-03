import math


def split_runs(points, corner_degrees=35):
    runs = [[points[0]]]
    for index in range(1, len(points)):
        runs[-1].append(points[index])
        if index < len(points) - 1:
            before = math.atan2(points[index][1] - points[index - 1][1], points[index][0] - points[index - 1][0])
            after = math.atan2(points[index + 1][1] - points[index][1], points[index + 1][0] - points[index][0])
            turn = abs((math.degrees(after - before) + 180) % 360 - 180)
            if turn > corner_degrees:
                runs.append([points[index]])
    return runs
