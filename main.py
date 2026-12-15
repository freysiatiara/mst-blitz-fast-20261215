import sys


def scan_packed(packed, n, s, wmin):
    # One-list union-find: parent[root] holds -size, others hold parent index.
    parent = [-1] * n
    mask = (1 << s) - 1
    ss = s + s
    total = 0
    taken = 0
    need = n - 1
    for p in packed:
        u = (p >> s) & mask
        v = p & mask
        ru = u
        while parent[ru] >= 0:
            nxt = parent[ru]
            if parent[nxt] >= 0:
                parent[ru] = parent[nxt]
            ru = nxt
        rv = v
        while parent[rv] >= 0:
            nxt = parent[rv]
            if parent[nxt] >= 0:
                parent[rv] = parent[nxt]
            rv = nxt
        if ru != rv:
            if parent[ru] > parent[rv]:
                ru, rv = rv, ru
            parent[ru] += parent[rv]
            parent[rv] = ru
            total += p >> ss
            taken += 1
            if taken == need:
                break
    if taken != need:
        return -1
    return total + taken * wmin


def scan_sorted(ws, us, vs, n):
    parent = [-1] * n
    total = 0
    taken = 0
    need = n - 1
    for w, u, v in zip(ws, us, vs):
        ru = u
        while parent[ru] >= 0:
            nxt = parent[ru]
            if parent[nxt] >= 0:
                parent[ru] = parent[nxt]
            ru = nxt
        rv = v
        while parent[rv] >= 0:
            nxt = parent[rv]
            if parent[nxt] >= 0:
                parent[rv] = parent[nxt]
            rv = nxt
        if ru != rv:
            if parent[ru] > parent[rv]:
                ru, rv = rv, ru
            parent[ru] += parent[rv]
            parent[rv] = ru
            total += w
            taken += 1
            if taken == need:
                break
    return total if taken == need else -1


def numpy_solve(data, n, m):
    # Fast path for large inputs; returns None to fall back to exact stdlib
    # whenever anything is outside int64-safe territory.
    import re
    if re.search(rb"[0-9]{19}", data):
        return None
    import warnings
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        import numpy as np
        arr = np.fromstring(data, dtype=np.int64, sep=" ")
    if arr.size < 2 + 3 * m:
        return None
    arr = arr[:2 + 3 * m]
    u = arr[2::3]
    v = arr[3::3]
    w = arr[4::3]
    s = max(1, (n - 1).bit_length())
    wmin = int(w.min())
    wmax = int(w.max())
    if wmax - wmin < (1 << (62 - 2 * s)):
        packed = ((w - wmin) << (2 * s)) | (u << s) | v
        packed.sort()
        return scan_packed(packed.tolist(), n, s, wmin)
    order = np.argsort(w, kind="stable")
    return scan_sorted(w[order].tolist(), u[order].tolist(),
                       v[order].tolist(), n)


def stdlib_solve(data, n, m):
    nums = list(map(int, data.split()))
    s = max(1, (n - 1).bit_length())
    ss = s + s
    it = iter(nums[2:2 + 3 * m])
    # Pack (weight, u, v) into one int; ordering by the packed value is
    # ordering by weight first, for negative weights too.
    packed = [(w << ss) | (u << s) | v for u, v, w in zip(it, it, it)]
    del nums
    if len(packed) > 65536 and len(packed) > 24 * n:
        # Dense graph: filter-Kruskal. Partition around a sampled pivot and
        # only sort/scan the light side; touch the heavy side only if the
        # light side does not already connect the graph.
        parent = [-1] * n
        mask = (1 << s) - 1
        total = 0
        taken = 0
        need = n - 1
        stack = [packed]
        while stack and taken < need:
            cur = stack.pop()
            if len(cur) > 65536 and len(cur) > 24 * (need - taken):
                step = max(1, len(cur) // 1024)
                sample = sorted(cur[::step])
                frac = min(0.25, max(0.02, 6.0 * (need - taken) / len(cur)))
                pivot = sample[min(len(sample) - 1,
                                   int(frac * len(sample)))]
                lo = [p for p in cur if p <= pivot]
                if lo and len(lo) < 0.9 * len(cur):
                    stack.append([p for p in cur if p > pivot])
                    stack.append(lo)
                    continue
            cur.sort()
            for p in cur:
                u = (p >> s) & mask
                v = p & mask
                ru = u
                while parent[ru] >= 0:
                    nxt = parent[ru]
                    if parent[nxt] >= 0:
                        parent[ru] = parent[nxt]
                    ru = nxt
                rv = v
                while parent[rv] >= 0:
                    nxt = parent[rv]
                    if parent[nxt] >= 0:
                        parent[rv] = parent[nxt]
                    rv = nxt
                if ru != rv:
                    if parent[ru] > parent[rv]:
                        ru, rv = rv, ru
                    parent[ru] += parent[rv]
                    parent[rv] = ru
                    total += p >> ss
                    taken += 1
                    if taken == need:
                        break
        return total if taken == need else -1
    packed.sort()
    return scan_packed(packed, n, s, 0)


def main():
    data = sys.stdin.buffer.read()
    # Parse the header by hand so trivially disconnected / single-vertex
    # cases exit before paying for a full parse.
    n = 0
    m = 0
    i = 0
    size = len(data)
    while i < size and not (48 <= data[i] <= 57):
        i += 1
    while i < size and 48 <= data[i] <= 57:
        n = n * 10 + data[i] - 48
        i += 1
    while i < size and not (48 <= data[i] <= 57):
        i += 1
    while i < size and 48 <= data[i] <= 57:
        m = m * 10 + data[i] - 48
        i += 1
    if n <= 1:
        sys.stdout.write("0\n")
        return
    if m < n - 1:
        sys.stdout.write("-1\n")
        return
    ans = None
    if size >= 3000000:
        try:
            ans = numpy_solve(data, n, m)
        except Exception:
            ans = None
    if ans is None:
        ans = stdlib_solve(data, n, m)
    sys.stdout.write(str(ans) + "\n")


if __name__ == "__main__":
    main()
