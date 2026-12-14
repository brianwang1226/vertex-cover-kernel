import os

_BITS = [1 << i for i in range(64)]


def greedy_mis(adj, mask):
    """Size of a greedy independent set: a lower bound for the search.

    Repeatedly take a vertex of smallest remaining degree; that tends to
    leave the most room for the vertices taken afterwards.
    """
    chosen = 0
    rest = mask
    while rest:
        best_v = -1
        best_d = 99
        m = rest
        while m:
            bit = m & -m
            v = bit.bit_length() - 1
            m ^= bit
            d = (adj[v] & rest).bit_count()
            if d < best_d:
                best_d = d
                best_v = v
                if d == 0:
                    break
        chosen += 1
        rest &= ~(_BITS[best_v] | adj[best_v])
    return chosen


def clique_cover_bound(adj, mask, limit):
    """Upper bound on the independence number of the induced subgraph.

    Greedily partition the remaining vertices into cliques; an independent
    set takes at most one vertex from each clique, so the number of
    cliques bounds its size.  Stops early once the count passes ``limit``,
    because the caller only needs to know the bound cannot prune.
    """
    colours = 0
    uncoloured = mask
    while uncoloured:
        colours += 1
        if colours > limit:
            return colours
        avail = uncoloured
        while avail:
            bit = avail & -avail
            v = bit.bit_length() - 1
            uncoloured ^= bit
            avail &= adj[v]
    return colours


def min_vertex_cover(n, adj):
    # Isolated vertices are never in a minimum cover, and the cover is the
    # complement of a maximum independent set, so solve for the latter on
    # the vertices that have at least one edge.
    active = 0
    for v in range(n):
        if adj[v]:
            active |= _BITS[v]
    if not active:
        return 0
    active_count = active.bit_count()

    best = greedy_mis(adj, active)
    if clique_cover_bound(adj, active, best) <= best:
        return active_count - best

    bits = _BITS

    def search(mask, cur):
        nonlocal best
        while True:
            if not mask:
                if cur > best:
                    best = cur
                return
            if cur + mask.bit_count() <= best:
                return
            # One scan: a vertex of degree at most one can always be taken
            # into some maximum independent set (swap it for its neighbour),
            # so reduce immediately; otherwise remember a vertex of
            # maximum degree to branch on.
            branch_v = -1
            branch_d = -1
            reduced = False
            m = mask
            while m:
                bit = m & -m
                v = bit.bit_length() - 1
                m ^= bit
                d = (adj[v] & mask).bit_count()
                if d <= 1:
                    cur += 1
                    mask &= ~(bit | adj[v])
                    reduced = True
                    break
                if d > branch_d:
                    branch_d = d
                    branch_v = v
            if not reduced:
                break
        # The clique-cover bound only has a chance to prune when the
        # remaining vertices are not far above what is still needed;
        # computing it on every node costs more than it saves there.
        if mask.bit_count() - (best - cur) <= 12:
            if cur + clique_cover_bound(adj, mask, best - cur) <= best:
                return
        bit = bits[branch_v]
        # Take the branching vertex, then leave it out.
        search(mask & ~(bit | adj[branch_v]), cur + 1)
        search(mask & ~bit, cur)

    search(active, 0)
    return active_count - best


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    names = []
    try:
        names = [name for name in os.listdir(in_dir) if name.endswith(".in")]
    except OSError:
        names = []
    if names:
        name = sorted(names)[0]
        with open(os.path.join(in_dir, name), "rb") as fh:
            data = fh.read()
        out_name = name[:-3] + ".out"
    else:
        # Local sample runs only; grading always mounts /input and closes
        # standard input, so this path is never taken there.
        import sys

        data = sys.stdin.buffer.read()
        out_name = None
    nums = list(map(int, data.split()))
    if not nums:
        return
    pos = 1
    answers = []
    for _ in range(nums[0]):
        n = nums[pos]
        m = nums[pos + 1]
        pos += 2
        adj = [0] * n
        for _ in range(m):
            u = nums[pos]
            v = nums[pos + 1]
            pos += 2
            if u != v:
                adj[u] |= _BITS[v]
                adj[v] |= _BITS[u]
        answers.append(str(min_vertex_cover(n, adj)))
    text = "\n".join(answers) + "\n"
    if out_name is None:
        import sys

        sys.stdout.write(text)
    else:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, out_name), "w") as fh:
            fh.write(text)


if __name__ == "__main__":
    main()
