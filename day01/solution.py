from collections import defaultdict
from pathlib import Path

def solve():
    input_path = Path(__file__).with_name("input.txt")
    with input_path.open("r", encoding="utf-8") as f:
        nums = [int(line) for line in f if line.strip()]

    # PART - 1

    freq_map = defaultdict(int)

    for n in nums:
        freq_map[n] -= 1

    sorted_freq_map = sorted(freq_map.items(), key=lambda x: x[1])

    key = 1
    for k, _ in sorted_freq_map[:3]:
        key *= k

    print(key)

    # PART - 2

    key = 1
    for k, _ in sorted_freq_map[-3:]:
        key *= k

    print(key)


def main():
    solve()

if __name__ == "__main__":
    main()