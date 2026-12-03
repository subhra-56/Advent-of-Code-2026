from pathlib import Path

def solve():
    input_path = Path(__file__).with_name("input.txt")
    with input_path.open("r", encoding="utf-8") as f:
        grid = [list(line.strip()) for line in f if line.strip()]

    n = len(grid)
    m = len(grid[0])

    sq = min(n, m)
    ans = 0

    # PART - I

    def chk(i, j, l):
        if grid[i][j] == '.':
            return False
        if grid[i+l][j] == '.':
            return False
        if grid[i][j+l] == '.':
            return False
        if grid[i+l][j+l] == '.':
            return False
        return True

    for l in range(1, sq+1):
        for i in range(n-l):
            for j in range(m-l):
                if chk(i, j, l):
                    ans += 1 

    print(ans)

    # PART - II

    def chk1(i, j, l):
        cnt = 0
        for k in range(l):
            if (
                grid[i][j + k] == '#'
                and grid[i + k][j + l] == '#'
                and grid[i + l][j + l - k] == '#'
                and grid[i + l - k][j] == '#'
            ):
                cnt += 1
        return cnt

    ans = 0
    for l in range(1, sq + 1):
        for i in range(n - l):
            for j in range(m - l):
                ans += chk1(i, j, l)

    print(ans)
    



def main():
    solve()

if __name__ == "__main__":
    main()