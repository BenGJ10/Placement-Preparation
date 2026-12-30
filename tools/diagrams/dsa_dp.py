"""Diagrams for DSA: Dynamic Programming."""
from algo import *
from gen import Diagram

SUBJECT_DIR = "DSA"


def intro(OUT):
    d = Diagram("dp-overlap", "The same questions again and again", W, 400, "ways(5) = ways(4) + ways(3). Orange and violet: calculated several times.")
    calltree(d, "ways", 5, 45, 95, 46, 68, {5: "grey", 4: "class", 3: "interface", 2: "abstract", 1: "white", 0: "white"}); d.box("n", 740, 80, 235, 80, "Without remembering\n15 calls for ways(5)\n2.7 million for ways(30)", **dict(BADBOX, size=14)); d.box("m", 740, 180, 235, 62, "With remembering\n6 and 31 calculations", **dict(OKBOX, size=14)); d.write(OUT)

    d = Diagram("top-down-bottom-up", "Two ways to the same result", W, 340, "The number of ways to climb 5 steps: 1 1 2 3 5 8.")
    d.group("g0", "az", 20, 72, 960, 118, "Top-down: recursion + remembering"); d.group("g1", "region", 20, 202, 960, 118, "Bottom-up: fill a table")
    v = [1, 1, 2, 3, 5, 8]
    for k, y in enumerate((112, 242)):
        for i in range(6): cell(d, f"c{k}{i}", 60 + i * 105, y, 62, 46, v[i], "sub" if i < 2 else "class" if k == 0 else "interface", 18); mid(d, 91 + i * 105, y + 62, f"ways({i})", 12)
        for i in range(5):
            if k == 0: arr(d, (165 + i * 105, y + 23), (124 + i * 105, y + 23), BLUE)
            else: arr(d, (122 + i * 105, y + 23), (163 + i * 105, y + 23), HOT)
    d.note(690, 130, "starts with the question ways(5) and asks", size=13); d.note(690, 150, "downwards until the base case", size=13); d.note(690, 260, "starts with the base case and", size=13); d.note(690, 280, "calculates upwards, without recursion", size=13); d.write(OUT)

    a = [2, 7, 9, 3, 1]; dp = [2, 7, 11, 11, 12]
    d = Diagram("house-robber", "House Robber", W, 370, "Neighbouring houses may not both be robbed. dp[i] = best result for the houses 0 to i.")
    f = cells(d, "a", 190, 95, a, {0: "sub", 2: "sub", 4: "sub"}, 110, 50, size=19, label="money", lw=16); cells(d, "p", 190, 215, dp, {4: "interface", 3: "class", 2: "class"}, 110, 50, size=19, label="dp", lw=16)
    d.line([(f(2), 267), (f(2), 300), (f(4), 300), (f(4), 268)], color=GOOD, width=2.4, arrow=True); mid(d, f(3), 320, "take: 11 + 1 = 12", 14, "#166534", "bold"); d.line([(f(3) + 10, 213), (f(3) + 10, 190), (f(4) - 10, 190), (f(4) - 10, 213)], color=BLUE, width=2.4, arrow=True); mid(d, f(3.5), 182, "leave: 11", 14, "#1E3A8A", "bold")
    d.note(770, 232, "max(11, 12) = 12", size=17, weight="bold", color="#9A3412"); d.note(770, 254, "houses 0, 2 and 4", size=14); mid(d, 500, 354, "dp[i] = max(dp[i − 1], dp[i − 2] + money[i])", 16, "#0F172A", "bold"); d.write(OUT)

    d = Diagram("dp-families", "Families of DP problems", W, 420, "What does somebody need to know in order to continue? This is the state.")
    for i, (n, s, e, k) in enumerate((("Linear", "dp[i]", "stairs, robber, coins", "class"), ("Grid", "dp[row][col]", "paths, squares", "class"), ("Knapsack", "dp[i][sum]", "partition, target sum", "sub"), ("Two strings", "dp[i][j]", "LCS, edit distance", "sub"), ("Ending at i", "dp[i]", "longest increasing subseq.", "interface"), ("State machine", "dp[day][state]", "stocks", "interface"), ("Range", "dp[left][right]", "matrix chain, balloons", "abstract"), ("Tree or set", "dp[node], dp[mask]", "robber III, salesman", "abstract"))):
        x = 25 + (i % 4) * 240; y = 85 + (i // 4) * 160; cell(d, f"n{i}", x, y, 230, 38, n, k, 16); d.box(f"s{i}", x, y + 40, 230, 38, s, **C(CODE, size=15)); mid(d, x + 115, y + 102, e, 13.5)
    mid(d, 500, 402, "Time = number of states × work per state", 16, "#0F172A", "bold"); d.write(OUT)


def optimize(OUT):
    d = Diagram("four-steps", "From the idea to the short solution", W, 270, "Subset sum with n numbers and the target T.")
    steps(d, [("1  Recursion\ntake or leave\n\nO(2ⁿ) time", dict(BADBOX, size=14)), ("2  Memoization\n+ remember (i, rest)\n\nO(n · T) time\nO(n · T) memory", dict(WARN, size=14)), ("3  Table\nloops instead of calls\n\nO(n · T) time\nO(n · T) memory", dict(BLUEBOX, size=14)), ("4  One row\nonly what is needed\n\nO(n · T) time\nO(T) memory", dict(OKBOX, size=14))], y=85, h=135); mid(d, 500, 252, "Each step changes only a few lines, and each one can be explained.", 14, "#0F172A", "bold"); d.write(OUT)

    nums = [3, 4, 5, 2]; T = 9; t = [[s == 0 for s in range(T + 1)]]
    for x in nums: t.append([t[-1][s] or (s >= x and t[-1][s - x]) for s in range(T + 1)])
    d = Diagram("subset-sum-table", "Can a part of {3, 4, 5, 2} have the sum 9?", W, 400, "Row: which numbers may be used. Column: the sum.")
    at = grid(d, "g", 150, 105, [["✓" if v else "" for v in r] for r in t], 58, 46, {(r, c): "sub" for r in range(5) for c in range(T + 1) if t[r][c]}, 17, ("none", "+ 3", "+ 4", "+ 5", "+ 2"), range(T + 1))
    d.boxes["g3_9"].update(fill="#FFEDD5", stroke="#F97316"); d.boxes["g2_9"].update(fill="#DBEAFE", stroke="#3B82F6"); d.boxes["g2_4"].update(fill="#DBEAFE", stroke="#3B82F6")
    d.box("n", 750, 105, 230, 230, "Orange: row + 5, sum 9\nleave the 5:\nlook straight up at 9 → no\n\ntake the 5:\nlook at 9 − 5 = 4 → yes\n\nSo 4 + 5 = 9 works.", **dict(WARN, size=14)); mid(d, 440, 372, "Every cell needs only the row directly above it.", 14, "#0F172A", "bold"); d.write(OUT)

    d = Diagram("backward-forward", "One row: the direction decides", W, 400, "Only one number: 3. Which sums are possible? dp[s] = dp[s] or dp[s − 3].")
    for k, (y, n, res, order, txt, k2) in enumerate(((95, "backwards", {0, 3}, (6, 3), "dp[6] looks at dp[3] before it is changed: the 3 is used once", "sub"), (245, "forwards", {0, 3, 6}, (3, 6), "dp[6] looks at the new dp[3]: the 3 is used twice", "interface"))):
        f = cells(d, f"r{k}", 190, y, ["✓" if i in res else "" for i in range(8)], {i: k2 for i in res}, 74, 48, size=18, idx=True, label=n, lw=20)
        d.line([(f(0), y - 2), (f(0), y - 18), (f(3) - 8, y - 18), (f(3) - 8, y - 2)], color=GOOD, width=2, arrow=True)
        d.line([(f(3) + 8, y - 2), (f(3) + 8, y - 18), (f(6), y - 18), (f(6), y - 2)], color=GREY if k == 0 else HOT, width=2, arrow=True, dashed=k == 0)
        d.note(190, y + 90, txt, size=14, weight="bold", color="#166534" if k == 0 else "#9A3412"); arr(d, *(((910, y + 24), (810, y + 24)) if k == 0 else ((810, y + 24), (910, y + 24))), GREY)
    mid(d, 500, 380, "Backwards: each item once (0/1). Forwards: any number of times (unbounded).", 15, "#0F172A", "bold"); d.write(OUT)


def one_two(OUT):
    dp = [0]
    for s in range(1, 12): dp.append(1 + min(dp[s - c] for c in (1, 2, 5) if c <= s))
    d = Diagram("coin-change", "As few coins as possible", W, 330, "Coins 1, 2 and 5. dp[s] = smallest number of coins for the amount s.")
    f = cells(d, "a", 60, 170, dp, {11: "interface", 10: "class", 9: "class", 6: "sub"}, 74, 52, size=19, idx=True)
    for i, (s, c, h, col) in enumerate(((10, 1, 150, BLUE), (9, 2, 126, BLUE), (6, 5, 102, GOOD))): x = f(11) + (i - 1) * 14; d.line([(f(s), 168), (f(s), h), (x, h), (x, 168)], color=col, width=2.2, arrow=True); d.note(f(s) - 8, h + 12, f"+ coin {c}", size=13, color=col, weight="bold", anchor="end")
    mid(d, 500, 285, f"dp[11] = 1 + min(dp[10], dp[9], dp[6]) = 1 + min({dp[10]}, {dp[9]}, {dp[6]}) = {dp[11]}", 17, "#0F172A", "bold"); mid(d, 500, 310, "namely 5 + 5 + 1", 14); d.write(OUT)

    d = Diagram("coin-loops", "Which loop is on the outside?", W, 330, "Coins 1 and 2, amount 3.")
    d.group("g0", "region", 20, 75, 470, 235, "Coins outside: combinations"); d.group("g1", "asg", 510, 75, 470, 235, "Amount outside: orders")
    d.note(45, 125, "First all the 1s, then all the 2s.", size=15, weight="bold"); d.note(535, 125, "Any coin can be the last one, every time.", size=15, weight="bold")
    def co(p, x, y, l): [ball(d, f"{p}{i}", x + i * 50, y, v, "class" if v == 1 else "interface", 21, 16) for i, v in enumerate(l)]
    co("a", 70, 165, (1, 1, 1)); co("b", 270, 165, (1, 2)); d.note(45, 232, "2 + 1 never occurs: after the 2s, no 1 follows.", size=14); mid(d, 255, 285, "2 ways", 19, "#166534", "bold")
    co("c", 560, 165, (1, 1, 1)); co("e", 740, 165, (1, 2)); co("f", 880, 165, (2, 1)); d.note(535, 232, "1 + 2 and 2 + 1 are counted separately.", size=14); mid(d, 745, 285, "3 ways", 19, "#9A3412", "bold"); d.write(OUT)

    g = [[1] * 7 for _ in range(3)]
    for r in range(1, 3):
        for c in range(1, 7): g[r][c] = g[r - 1][c] + g[r][c - 1]
    d = Diagram("grid-paths", "How many ways lead to the target?", W, 310, "Only right and down. Each cell = the one above + the one on the left.")
    at = grid(d, "g", 60, 85, g, 78, 56, {**{(0, c): "class" for c in range(7)}, **{(r, 0): "class" for r in range(3)}, (2, 6): "sub", (1, 4): "object", (2, 3): "object", (2, 4): "interface"}, 19)
    d.box("n", 645, 85, 330, 168, f"Orange: {g[1][4]} + {g[2][3]} = {g[2][4]}\n\nBlue: only one way, straight ahead\n\nGreen: {g[2][6]} ways in total\n= C(8, 2)", **dict(INFO, size=15)); mid(d, 333, 285, "Fill it row by row, from left to right.", 14, "#0F172A", "bold"); d.write(OUT)

    c = [[1, 3, 1], [1, 5, 1], [4, 2, 1]]; m = [[0] * 3 for _ in range(3)]
    for r in range(3):
        for q in range(3): m[r][q] = c[r][q] + (0 if r == q == 0 else min(m[r - 1][q] if r else 99, m[r][q - 1] if q else 99))
    d = Diagram("min-path-sum", "The cheapest way through the grid", W, 330, "Cost of a cell + the cheaper of the two predecessors.")
    pt = {(0, 0): "sub", (0, 1): "sub", (0, 2): "sub", (1, 2): "sub", (2, 2): "sub"}
    mid(d, 175, 92, "costs", 16, "#0F172A", "bold"); grid(d, "a", 55, 105, c, 80, 60, pt, 20); arr(d, (315, 195), (395, 195)); mid(d, 540, 92, "dp", 16, "#0F172A", "bold"); grid(d, "b", 420, 105, m, 80, 60, {**pt, (2, 1): "interface"}, 20)
    d.box("n", 700, 110, 275, 160, f"Green: 1 + 3 + 1 + 1 + 1 = {m[2][2]}\n\nThe neighbour below the start (1)\nis cheaper than the one on the\nright (3), but the way through it\nis more expensive in the end.", **dict(OKBOX, size=14)); d.write(OUT)

    g = ["10100", "10111", "11111", "10010"]; m = [[0] * 5 for _ in range(4)]
    for r in range(4):
        for q in range(5):
            if g[r][q] == "1": m[r][q] = 1 + (min(m[r - 1][q], m[r][q - 1], m[r - 1][q - 1]) if r and q else 0)
    d = Diagram("maximal-square", "The largest square of ones", W, 340, "dp = side length of the largest square that has its bottom right corner here.")
    sq = {(1, 2): "sub", (1, 3): "sub", (2, 2): "sub", (2, 3): "sub"}; grid(d, "a", 50, 100, [list(r) for r in g], 56, 48, sq, 18); arr(d, (345, 196), (405, 196)); grid(d, "b", 420, 100, m, 56, 48, {(1, 2): "class", (1, 3): "class", (2, 2): "class", (2, 3): "interface", (2, 4): "interface"}, 18)
    mid(d, 190, 88, "matrix", 15, "#0F172A", "bold"); mid(d, 560, 88, "dp", 15, "#0F172A", "bold"); d.box("n", 725, 100, 250, 192, "Orange\n1 + min(1, 1, 1) = 2\n\nIf one of the three blue\nneighbours were 0, the square\nwould have a gap there.\n\nArea: 2 · 2 = 4", **dict(WARN, size=14)); d.write(OUT)


def subsequences(OUT):
    it = (("Book", 1, 15), ("Camera", 3, 50), ("Laptop", 4, 60)); t = [[0] * 6]
    for _, w, v in it: t.append([max(t[-1][c], t[-1][c - w] + v if c >= w else 0) for c in range(6)])
    d = Diagram("knapsack-table", "The 0/1 knapsack", W, 370, "Capacity 5 kg. Row: which items are allowed. Column: how much the bag may carry.")
    grid(d, "g", 200, 110, t, 76, 50, {(3, 5): "interface", (2, 5): "class", (2, 1): "sub"}, 18, ("no item", "+ Book (1 kg, 15)", "+ Camera (3 kg, 50)", "+ Laptop (4 kg, 60)"), range(6))
    d.box("n", 690, 105, 285, 205, f"Orange: the laptop, 5 kg\nleave it: {t[2][5]} (blue, straight up)\n\ntake it: 60 + the best for the\nremaining 5 − 4 = 1 kg\n= 60 + {t[2][1]} = 75 (green)\n\nmax({t[2][5]}, 75) = {t[3][5]}", **dict(WARN, size=14)); mid(d, 500, 348, "Book + laptop = 75 beats book + camera = 65.", 15, "#0F172A", "bold"); d.write(OUT)

    d = Diagram("target-sum", "Plus and minus become a subset", W, 340, "Numbers 1 1 1 1 1, wanted result 3.")
    s = "+ + + + −".split(); f = cells(d, "a", 90, 95, [f"{x}1" for x in s], {i: "sub" if s[i] == "+" else "red" for i in range(5)}, 84, 52, size=19); d.note(540, 127, "= 3", size=22, weight="bold", color="#0F172A")
    mid(d, f(1.5), 172, "P = sum of the numbers with +", 14, "#166534", "bold"); mid(d, f(4) + 20, 172, "N", 15, "#991B1B", "bold")
    d.box("n", 640, 90, 335, 100, "P + N = total\nP − N = target\nAdded up: 2P = total + target", **dict(BLUEBOX, size=16)); mid(d, 500, 245, "P = (5 + 3) / 2 = 4", 20, "#0F172A", "bold"); mid(d, 500, 278, "New question: how many subsets have the sum 4?", 17, HOT, "bold"); mid(d, 500, 308, "Five of them, because one of the five 1s is left out each time.", 14); d.write(OUT)


def strings(OUT):
    a, b = "abcde", "ace"; t = [[0] * 4 for _ in range(6)]
    for i in range(1, 6):
        for j in range(1, 4): t[i][j] = t[i - 1][j - 1] + 1 if a[i - 1] == b[j - 1] else max(t[i - 1][j], t[i][j - 1])
    d = Diagram("lcs-table", "Longest common subsequence of abcde and ace", W, 440, "dp[i][j]: the first i letters of abcde and the first j letters of ace.")
    at = grid(d, "g", 110, 110, t, 78, 48, {(1, 1): "sub", (3, 2): "sub", (5, 3): "sub"}, 18, ["–"] + list(a), ["–"] + list(b))
    d.box("n", 510, 105, 465, 100, "Same letter: diagonally + 1 (green)\nBoth letters belong together. This happens for a, c and e.\nThe way back over the green cells gives \"ace\".", **dict(OKBOX, size=14)); d.box("m", 510, 225, 465, 100, "Different letters: the larger of above and left\nOne of the two letters isn't needed.\nTry both and keep the better result.", **dict(BLUEBOX, size=14)); mid(d, 742, 370, f"Result: {t[5][3]}, at the bottom right", 17, "#0F172A", "bold"); d.write(OUT)

    a, b = "horse", "ros"; t = [[i + j if i * j == 0 else 0 for j in range(4)] for i in range(6)]
    for i in range(1, 6):
        for j in range(1, 4): t[i][j] = t[i - 1][j - 1] if a[i - 1] == b[j - 1] else 1 + min(t[i - 1][j - 1], t[i - 1][j], t[i][j - 1])
    d = Diagram("edit-distance", "From horse to ros", W, 440, "Each cell: how many changes turn the first i letters into the first j letters.")
    grid(d, "g", 110, 110, t, 78, 48, {**{(0, j): "grey" for j in range(4)}, **{(i, 0): "grey" for i in range(6)}, (4, 2): "abstract", (4, 3): "class", (5, 2): "object", (5, 3): "interface"}, 18, ["–"] + list(a), ["–"] + list(b))
    d.note(510, 125, "The orange cell: e and s are different", size=16, weight="bold", color="#0F172A")
    for i, (k, n, v, x) in enumerate((("abstract", "Replace", t[4][2], "diagonal: replace e by s"), ("class", "Delete", t[4][3], "above: delete the e"), ("object", "Insert", t[5][2], "left: insert the s"))): cell(d, f"l{i}", 510, 145 + i * 54, 44, 42, v, k, 17); d.note(568, 163 + i * 54, n, size=15, weight="bold"); d.note(568, 181 + i * 54, x, size=13)
    d.note(510, 330, f"1 + min({t[4][2]}, {t[4][3]}, {t[5][2]}) = {t[5][3]}", size=20, weight="bold", color="#9A3412"); d.note(510, 362, "horse → rorse → rose → ros", size=16, weight="bold", color="#166534"); d.note(510, 384, "Same letter: take over the diagonal value for free.", size=14); d.write(OUT)

    d = Diagram("palindrome-expand", "Expanding from the centre", W, 320, "Every palindrome has a centre: a letter (odd length) or a gap (even length).")
    f = cells(d, "a", 90, 110, "babad", {1: "sub", 0: "interface", 2: "interface"}, 72, 50, size=20); g = cells(d, "b", 560, 110, "cbbd", {1: "interface", 2: "interface"}, 72, 50, size=20)
    d.line([(f(1) - 6, 180), (f(0), 180)], color=HOT, width=2.4, arrow=True); d.line([(f(1) + 6, 180), (f(2), 180)], color=HOT, width=2.4, arrow=True); mid(d, f(1), 205, "centre: a letter", 14, "#166534", "bold"); mid(d, f(1), 226, "b = b, further not possible: \"bab\"", 14)
    x = (g(1) + g(2)) / 2; d.line([(x, 95), (x, 175)], color=GOOD, width=3); mid(d, x, 205, "centre: a gap", 14, "#166534", "bold"); mid(d, x, 226, "b = b, then c ≠ d: \"bb\"", 14); mid(d, 500, 288, "2n − 1 centres, each at most n steps: O(n²) time, O(1) memory", 15, "#0F172A", "bold"); d.write(OUT)


def lis(OUT):
    a = [10, 9, 2, 5, 3, 7, 101, 18]; dp = [1] * 8
    for i in range(8): dp[i] = 1 + max([dp[j] for j in range(i) if a[j] < a[i]] or [0])
    d = Diagram("lis-dp", "Longest increasing subsequence", W, 340, "dp[i] = length of the longest one that ends exactly at i.")
    f = cells(d, "a", 130, 150, a, {2: "sub", 4: "sub", 5: "interface", 3: "class"}, 92, 50, size=18, label="a", lw=16); cells(d, "p", 130, 215, dp, {5: "interface", 6: "object", 7: "object"}, 92, 50, size=18, label="dp", lw=16)
    for j, h, c in ((2, 96, "#94A3B8"), (3, 114, BLUE), (4, 132, GOOD)): x = f(5) + (j - 3) * 14; d.line([(f(j), 148), (f(j), h), (x, h), (x, 148)], color=c, width=2.2, arrow=True)
    d.note(f(5) + 30, 110, "7 can follow 2, 5 or 3.", size=14, weight="bold"); d.note(f(5) + 30, 130, "The best has length 2, so 3.", size=14); mid(d, 500, 312, "The answer is the largest value in dp: 4, for example 2 3 7 18.", 16, "#0F172A", "bold"); d.write(OUT)

    d = Diagram("lis-tails", "The smallest end for each length", W, 440, "Larger than everything: append. Otherwise: replace the first element that is not smaller.")
    from bisect import bisect_left
    tail = []
    for i, x in enumerate(a):
        p = bisect_left(tail, x); new = p == len(tail); old = None if new else tail[p]
        if new: tail.append(x)
        else: tail[p] = x
        y = 80 + i * 41; cell(d, f"x{i}", 80, y, 60, 34, x, "grey", 15); arr(d, (142, y + 17), (196, y + 17), GREY); cells(d, f"t{i}", 200, y, list(tail), {p: "sub" if new else "interface"}, 74, 34, size=15); d.note(540, y + 22, f"append: length {len(tail)} is possible" if new else f"replace {old} by {x}: a better end for length {p + 1}", size=14, weight="bold", color="#166534" if new else "#9A3412")
    d.note(80, 426, "Only the length is right: 4. The row itself doesn't have to be a valid subsequence.", size=14, weight="bold", color="#0F172A"); d.write(OUT)

    d = Diagram("envelopes", "Envelopes: why sort the height in descending order?", W, 330, "Envelopes (width, height): (5,4) (6,4) (6,7) (2,3). Then look for the LIS of the heights.")
    for k, (y, t, l, h, r) in enumerate(((100, "ascending: wrong", ((2, 3), (5, 4), (6, 4), (6, 7)), (0, 1, 3), "heights 3 4 4 7: here it still works by luck"), (205, "descending: right", ((2, 3), (5, 4), (6, 7), (6, 4)), (0, 1, 2), "heights 3 4 7 4: LIS 3 4 7, so 3 envelopes"))):
        d.note(40, y + 27, t, size=15, weight="bold", color="#991B1B" if not k else "#166534")
        for i, (w, z) in enumerate(l): cell(d, f"e{k}{i}", 220 + i * 100, y, 88, 44, f"({w}, {z})", "sub" if i in h else "grey", 15)
        d.note(640, y + 27, r, size=14)
    d.note(40, 178, "With (6,3) (6,4) (6,7), ascending order would give 3 envelopes, although none of them fits into another.", size=14, color="#991B1B"); mid(d, 500, 300, "In descending order, two envelopes of the same width can never both be in an increasing sequence.", 14, "#0F172A", "bold"); d.write(OUT)


def machines(OUT):
    d = Diagram("stock-states", "Buying and selling as a state machine", W, 330, "On every day, you are in one of two states.")
    chip(d, "f", 170, 130, 200, 84, "free\nI own no share", "sub", 17); chip(d, "h", 630, 130, 200, 84, "hold\nI own a share", "interface", 17)
    arr(d, (372, 150), (628, 150)); mid(d, 500, 140, "buy: − price", 16, HOT, "bold"); arr(d, (628, 196), (372, 196), GOOD); mid(d, 500, 220, "sell: + price", 16, GOOD, "bold")
    for x, s in ((170, 1), (830, -1)): d.line([(x, 155), (x - s * 60, 155), (x - s * 60, 192), (x - s * 3, 192)], color=GREY, width=2, arrow=True)
    d.note(24, 178, "do nothing", size=13); d.note(900, 178, "do nothing", size=13); mid(d, 270, 250, "start: 0", 14, "#166534", "bold"); mid(d, 730, 250, "start: −∞", 14, "#9A3412", "bold"); mid(d, 500, 300, "free = max(free, hold + price)  and  hold = max(hold, free − price)", 15, "#0F172A", "bold"); d.write(OUT)

    p = [3, 2, 6, 5, 0, 3]
    d = Diagram("stock-profit", "Any number of transactions: take every rise", W, 380, "Prices 3 2 6 5 0 3.")
    X = lambda i: 110 + i * 125; Y = lambda v: 310 - v * 34; d.line([(80, 80), (80, 310), (790, 310)], color="#334155", width=2)
    for i in range(5): up = p[i + 1] > p[i]; link(d, (X(i), Y(p[i])), (X(i + 1), Y(p[i + 1])), 17, GOOD if up else "#CBD5E1", 4 if up else 2, arrow=False)
    for i, v in enumerate(p): ball(d, f"p{i}", X(i), Y(v), v, "sub" if i in (1, 2, 4, 5) else "grey", 17, 15); mid(d, X(i), 345, f"day {i}", 12)
    d.note(X(1) + 8, 165, "+4", size=20, weight="bold", color="#166534"); d.note(X(4) + 14, 240, "+3", size=20, weight="bold", color="#166534"); d.note(810, 190, "4 + 3 = 7", size=22, weight="bold", color="#166534"); d.note(810, 220, "Falling days are", size=14); d.note(810, 238, "simply left out.", size=14); d.write(OUT)

    d = Diagram("stock-cooldown", "With a waiting day after each sale", W, 350, "The new state “sold” makes sure that you can't buy on the next day.")
    chip(d, "f", 80, 110, 190, 76, "free\nmay buy", "sub", 17); chip(d, "h", 405, 110, 190, 76, "hold\nowns a share", "interface", 17); chip(d, "s", 730, 110, 190, 76, "sold\nsold today", "abstract", 17)
    arr(d, (272, 148), (403, 148)); mid(d, 338, 138, "buy: − price", 13, HOT, "bold"); arr(d, (597, 148), (728, 148), GOOD); mid(d, 662, 138, "sell: + price", 13, GOOD, "bold"); d.line([(825, 188), (825, 250), (175, 250), (175, 190)], color=PURPLE, width=2.4, arrow=True); mid(d, 500, 240, "the waiting day is over", 14, PURPLE, "bold"); mid(d, 500, 310, "There is no arrow from sold to hold. That is the whole rule.", 16, "#0F172A", "bold"); d.write(OUT)


def partition(OUT):
    d = Diagram("matrix-chain", "Which multiplication comes last?", W, 370, "A (10 × 30), B (30 × 5), C (5 × 60). The result is the same, the effort isn't.")
    for k, (x, l, cl, r, tot, ty) in enumerate(((20, ("A · B", "10·30·5 = 1,500", "10 × 5"), ("C", "", "5 × 60"), "last: 10·5·60 = 3,000", "4,500", "sub"), (510, ("A", "", "10 × 30"), ("B · C", "30·5·60 = 9,000", "30 × 60"), "last: 10·30·60 = 18,000", "27,000", "red"))):
        d.group(f"g{k}", "region" if not k else "secure", x, 72, 470, 275, "(A · B) · C" if not k else "A · (B · C)")
        cell(d, f"t{k}", x + 110, 105, 250, 48, r, "interface", 15)
        for i, q in enumerate((l, cl)): cx = x + 25 + i * 230; d.box(f"p{k}{i}", cx, 200, 190, 74, q[0] + (f"\n{q[1]}" if q[1] else "") + f"\n{q[2]}", **C(BLUEBOX, size=14)); d.line([(x + 235, 153), (cx + 95, 200)], color="#94A3B8", width=2)
        mid(d, x + 235, 322, f"together {tot} multiplications", 16, "#166534" if not k else "#991B1B", "bold")
    d.write(OUT)

    d = Diagram("interval-order", "Fill the table diagonally", W, 400, "dp[i][j] for five elements. The number says when the cell is calculated.")
    K = ("grey", "class", "sub", "object", "interface"); grid(d, "g", 100, 105, [[(j - i + 1 if j >= i else "") for j in range(5)] for i in range(5)], 68, 50, {(i, j): K[j - i] if j >= i else "white" for i in range(5) for j in range(5)}, 18, [f"i = {i}" for i in range(5)], [f"j = {j}" for j in range(5)])
    for i in range(5): cell(d, f"l{i}", 520, 105 + i * 44, 34, 34, i + 1, K[i], 15); d.note(568, 127 + i * 44, ("length 1: the base case", "length 2", "length 3", "length 4", "length 5: the answer, dp[0][4]")[i], size=15, weight="bold" if i in (0, 4) else "normal")
    mid(d, 500, 382, "dp[i][j] needs all cells to its left and below it. They are shorter, so they are already finished.", 14, "#0F172A", "bold"); d.write(OUT)

    d = Diagram("burst-balloons", "Which balloon is burst last?", W, 340, "3 1 5 8 with an additional 1 at both ends. Suppose the 8 is the last one.")
    v = [1, 3, 1, 5, 8, 1]
    for i, x in enumerate(v): ball(d, f"b{i}", 140 + i * 130, 145, x, "grey" if i in (0, 5) else "interface" if i == 4 else "class", 34, 20)
    d.line([(230, 200), (570, 200)], color=BLUE, width=3); mid(d, 400, 224, "all of these are already gone: a problem of its own", 14, "#1E3A8A", "bold"); mid(d, 140, 215, "edge", 14); mid(d, 790, 215, "edge", 14); mid(d, 660, 215, "last", 14, "#9A3412", "bold")
    mid(d, 500, 272, "The 8 then has the edges as its neighbours: 1 · 8 · 1 = 8", 16, "#0F172A", "bold"); mid(d, 500, 300, "Asking for the first one would not help: its neighbours would move together and influence each other.", 14); d.write(OUT)


def advanced(OUT):
    d = Diagram("tree-dp", "House Robber on a tree", W, 390, "Each node returns two numbers: (with me, without me).")
    v = [3, 2, 3, None, 3, None, 1]; q = btree(d, "t", v, 40, 115, 460, 95, {0: "interface", 4: "sub", 6: "sub"}, 26, size=19)
    for i, t in ((4, "(3, 0)"), (6, "(1, 0)"), (1, "(2, 3)"), (2, "(3, 1)"), (0, "(7, 6)")): d.note(q[i][0] + 34, q[i][1] + (6 if i else -10), t, size=16, weight="bold", color="#166534" if i in (4, 6, 0) else "#1E3A8A")
    d.box("n", 610, 95, 365, 90, "with the root\n3 + left without (3) + right without (1)\n= 7", **dict(OKBOX, size=15)); d.box("m", 610, 205, 365, 90, "without the root\nmax(2, 3) + max(3, 1)\n= 6", **dict(BLUEBOX, size=15)); mid(d, 500, 368, "The answer is max(7, 6) = 7: the root and the two leaves.", 16, "#0F172A", "bold"); d.write(OUT)

    d = Diagram("rerooting", "Moving the root to a child", W, 400, "Sum of all distances. n = 6 nodes, the root moves from 0 to 2.")
    N = {"0": (180, 130), "1": (90, 240), "2": (330, 200), "3": (270, 310), "4": (370, 315), "5": (460, 265)}
    d.ring(365, 262, 122, "#22C55E", True, 2, "#F0FDF4"); d.ring(125, 188, 88, "#EF4444", True, 2, "#FEF2F2")
    graph(d, "n", N, [("0", "1"), ("0", "2", dict(color=HOT, width=3.4, arrow=True)), ("2", "3"), ("2", "4"), ("2", "5")], {"0": "red", "1": "red", "2": "sub", "3": "sub", "4": "sub", "5": "sub"}, 23, size=17); d.note(20, 335, "2 nodes: 1 farther away", size=14, weight="bold", color="#991B1B"); d.note(400, 125, "4 nodes: 1 closer", size=14, weight="bold", color="#166534")
    d.box("n", 580, 105, 395, 190, "answer(0) = 1 + 1 + 2 + 2 + 2 = 8\n\nanswer(2) = 8 − 4 + 2 = 6\n\nIn general, for a child w with size(w) nodes:\nanswer(w) = answer(v) − size(w) + (n − size(w))\n\nOne addition per edge, so O(n) for all nodes.", **dict(BLUEBOX, size=15)); d.write(OUT)

    d = Diagram("tsp-bitmask", "Travelling salesman: the set is the state", W, 370, "Four cities 0 to 3, start in 0. A state is (visited cities, current city).")
    P_ = {"0001, at 0": (130, 195), "0011, at 1": (370, 110), "0101, at 2": (370, 195), "1001, at 3": (370, 280), "0111, at 2": (620, 110), "0111, at 1": (620, 195), "1111, at 3": (860, 150)}
    for a, b, c in (("0001, at 0", "0011, at 1", 1), ("0001, at 0", "0101, at 2", 0), ("0001, at 0", "1001, at 3", 0), ("0011, at 1", "0111, at 2", 1), ("0101, at 2", "0111, at 1", 0), ("0111, at 2", "1111, at 3", 1), ("0111, at 1", "1111, at 3", 0)): (x1, y1), (x2, y2) = P_[a], P_[b]; d.line([(x1 + 80, y1), (x2 - 82, y2)], color=HOT if c else "#94A3B8", width=2.6 if c else 1.8, arrow=True)
    for i, (n, (x, y)) in enumerate(P_.items()): chip(d, f"n{i}", x - 80, y - 23, 160, 46, n, "grey" if i == 0 else "sub" if i == 6 else "class", 15)
    d.note(545, 262, "0111 = cities 0, 1 and 2 have been visited (read from the right)", size=13); mid(d, 500, 340, "How you came to a state doesn't matter, only the cheapest way there. This turns n! orders into 2ⁿ · n states.", 14, "#0F172A", "bold"); d.write(OUT)


def build(root):
    o = root / "Dynamic Programming" / "diagrams"
    for f in (intro, optimize, one_two, subsequences, strings, lis, machines, partition, advanced): f(o)
