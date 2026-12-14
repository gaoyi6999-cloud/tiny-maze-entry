import os
import sys
from collections import deque


def shortest(grid, rows, cols):
    start = None
    for x in range(rows):
        for y in range(cols):
            if grid[x][y] == "S":
                start = (x, y)
    seen = {start}
    queue = deque()
    queue.append((start[0], start[1], 0))
    while queue:
        x, y, dist = queue.popleft()
        if grid[x][y] == "E":
            return dist
        for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            inside = 0 <= nx < rows and 0 <= ny < cols
            if inside and grid[nx][ny] != "#" and (nx, ny) not in seen:
                seen.add((nx, ny))
                queue.append((nx, ny, dist + 1))
    return -1


def solve(text):
    tokens = text.split()
    if not tokens:
        return ""
    index = 1
    answers = []
    for _ in range(int(tokens[0])):
        rows, cols = int(tokens[index]), int(tokens[index + 1])
        grid = tokens[index + 2:index + 2 + rows]
        index += rows + 2
        answers.append(str(shortest(grid, rows, cols)))
    return "\n".join(answers)


def main():
    if os.path.isdir("/input") and os.listdir("/input"):
        os.makedirs("/output", exist_ok=True)
        for name in os.listdir("/input"):
            if name.endswith(".in"):
                with open("/input/" + name) as handle:
                    result = solve(handle.read())
                with open("/output/" + name[:-3] + ".out", "w") as handle:
                    handle.write(result)
    else:
        print(solve(sys.stdin.read()))


if __name__ == "__main__":
    main()
