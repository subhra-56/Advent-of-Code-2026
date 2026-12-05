from pathlib import Path

def solve():
    input_path = Path(__file__).with_name("input.txt")
    with input_path.open("r", encoding = "utf-8") as f:
        lst = []
        for line in f:
            lst.append(line.strip())

    # PART - 1
    def chk(code, m):
        match_s = list(code[:m])
        for i in range(0, len(code), m):
            for j in range(m):
                if i+j >= len(code):
                    break
                if match_s[j] != code[i+j]:
                    if match_s[j] != '?' and code[i+j] != '?':
                        return False
                    if match_s[j] == '?' and code[i+j] != '?':
                        match_s[j] = code[i+j]
        return True

    def calc(code):
        l = 1
        h = len(code)
        ans = h
        for i in range(l, h+1):
            if chk(code, i):
                ans = i
                break
        return ans

    ans = 0
    for code in lst:
        ans += calc(code)

    print(ans)

    # PART - II
    seq = "".join(lst)
    print(calc(seq))

def main():
    solve()

if __name__ == "__main__":
    main()