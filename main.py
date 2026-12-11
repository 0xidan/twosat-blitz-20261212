import sys


def solve() -> None:
    nums = list(map(int, sys.stdin.buffer.read().split()))
    if not nums:
        return
    pos = 1
    out = []
    for _ in range(nums[0]):
        n = nums[pos]
        m = nums[pos + 1]
        pos += 2
        size = 2 * n
        g = [[] for _ in range(size)]
        rg = [[] for _ in range(size)]
        # Literal encoding: variable i (0-based) -> false node 2i, true node
        # 2i+1. Negation flips the low bit. Clause (a or b): ~a -> b, ~b -> a.
        end = pos + 2 * m
        while pos < end:
            a = nums[pos]
            b = nums[pos + 1]
            pos += 2
            ai = (a - 1) * 2 + 1 if a > 0 else (-a - 1) * 2
            bi = (b - 1) * 2 + 1 if b > 0 else (-b - 1) * 2
            na = ai ^ 1
            nb = bi ^ 1
            g[na].append(bi)
            rg[bi].append(na)
            g[nb].append(ai)
            rg[ai].append(nb)

        # Kosaraju pass 1: finishing order, iterative with ~v as the
        # post-visit marker (visited is checked on pop, so duplicate
        # pushes from several parents are harmless).
        seen = bytearray(size)
        order = []
        append_order = order.append
        for start in range(size):
            if seen[start]:
                continue
            stack = [start]
            pop = stack.pop
            push = stack.append
            extend = stack.extend
            while stack:
                v = pop()
                if v < 0:
                    append_order(~v)
                    continue
                if seen[v]:
                    continue
                seen[v] = 1
                push(~v)
                extend(g[v])

        # Pass 2: components on the reversed graph, in reverse finishing
        # order. UNSAT the moment a variable shares a component with its
        # negation; stop there instead of labelling the rest.
        comp = [-1] * size
        sat = True
        cid = 0
        for start in reversed(order):
            if comp[start] != -1:
                continue
            stack = [start]
            comp[start] = cid
            pop = stack.pop
            push = stack.append
            while stack:
                v = pop()
                if comp[v ^ 1] == cid:
                    sat = False
                    break
                for w in rg[v]:
                    if comp[w] == -1:
                        comp[w] = cid
                        push(w)
            if not sat:
                break
            cid += 1
        out.append("SAT" if sat else "UNSAT")
    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    solve()
