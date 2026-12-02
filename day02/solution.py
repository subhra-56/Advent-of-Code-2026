from collections import defaultdict
from pathlib import Path

def solve():

    input_path = Path(__file__).with_name("input.txt")
    with input_path.open("r", encoding = "utf-8") as f:
        s = f.read().strip()

    # PART - I

    puzzle = "roygbv"
    pattern = {}

    for i, c in enumerate(puzzle):
        pattern[c] = i

    start = 0
    ans = 0
    for c in s:
        idx = pattern[c]
        if start >= idx:
            ans += (6 - start) + idx
        else:
            ans += idx - start
        start = idx

    print(ans)

    # PART - II

    cnt = defaultdict(int)
    for c in s:
        cnt[c] += 1

    ans = 0
    prev = 'r'
    for c in puzzle[0]+puzzle[:0:-1]:
        if cnt[c] > 0:
            ans += 6 * (cnt[c] - 1)
            if pattern[prev] >= pattern[c]:
                ans += 6 - pattern[prev] + pattern[c]
            else:
                ans += pattern[c] - pattern[prev]
            prev = c

    print(ans)


def main():
    solve()

if __name__ == "__main__":
    main()