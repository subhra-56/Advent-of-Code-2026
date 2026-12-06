from pathlib import Path
import sys
sys.setrecursionlimit(20000)

def solve():
    input_path = Path(__file__).with_name("input.txt")
    with input_path.open("r", encoding = "utf-8") as f:
        raw = f.read().strip().split()
        tokens = [tok.strip("[]") for tok in raw]

    # PART - I

    n = len(tokens)
    res = set()

    def calc(i, strt):
        op = tokens[i]
        if op == 'oct' or op == 'bksp':
            if op == 'bksp':
                return strt//10
            else:
                return int(f"{strt:o}") 
        elif '->' in op:
            old, new = op.split("->")
            return int(str(strt).replace(old, new))
        elif '*' in op:
            return strt * int(op[1:])
        elif  '/' in op:
            return strt//int(op[1:])
        else:
            return int(str(strt) + op)
            
    for i in range(n):
        for j in range(n):
            for k in range(n):
                res.add(calc(i, calc(j, calc(k, 0))))

    sum = 0
    for r in res:
        sum += r
    print(sum)

    # PART - II

    res.clear()
    sum = 0

    def dfs(val):
        if val in res:
            return
        res.add(val)

        for i in range(n):
            nxt = calc(i, val)
            if nxt > 0 and nxt <= 9999:
                dfs(nxt)

    dfs(0)

    for r in res:
        sum += r

    print(sum)

def main():
    solve()

if __name__ == "__main__":
    main()