import os


def solve(u_count, raw, raw_elems):
    full = (1 << u_count) - 1
    union = 0
    for m in raw:
        union |= m
    if union != full:
        return -1

    # Dedupe, then keep only maximal subsets. A subset contained in a
    # larger one is never the better pick: swapping in the larger one
    # keeps any cover a cover. Subsets are sorted by size first, so a
    # kept subset can only dominate a strictly smaller one.
    by_mask = {}
    for m, el in zip(raw, raw_elems):
        if m and m not in by_mask:
            by_mask[m] = el
    uniq = sorted(by_mask, key=int.bit_count, reverse=True)
    pool = []
    pool_sizes = []
    for m in uniq:
        ms = m.bit_count()
        dominated = False
        for k, ks in zip(pool, pool_sizes):
            if ks <= ms:
                break
            if m & ~k == 0:
                dominated = True
                break
        if not dominated:
            pool.append(m)
            pool_sizes.append(ms)

    # Renumber elements fewest-candidates first, smallest conflict set
    # breaking ties. After this the lowest set bit of the uncovered
    # mask is both the branch element and the first packing pick.
    # conflict[e] is the union of the subsets that contain e: two
    # elements in one conflict set can share a subset, so a set of
    # elements pairwise outside each other's conflicts (a packing)
    # needs one subset per element.
    counts = [0] * u_count
    conflict0 = [0] * u_count
    for m in pool:
        for e in by_mask[m]:
            counts[e] += 1
            conflict0[e] |= m
    elems = sorted(range(u_count),
                   key=lambda e: (counts[e], conflict0[e].bit_count()))
    new_idx = [0] * u_count
    for i, e in enumerate(elems):
        new_idx[e] = i
    cand = [[] for _ in range(u_count)]  # negated masks, per element
    conflict = [0] * u_count
    remapped = []
    for m in pool:
        idxs = [new_idx[e] for e in by_mask[m]]
        r = 0
        for i in idxs:
            r |= 1 << i
        remapped.append(r)
        neg = ~r
        for i in idxs:
            cand[i].append(neg)
            conflict[i] |= r
    pool = remapped
    neg_conflict = [~c for c in conflict]

    # prefix[d] is how many elements the d largest subsets could hold
    # at best. pool_sizes is already in descending order.
    prefix = [0]
    for s in pool_sizes:
        prefix.append(prefix[-1] + s)

    # Greedy cover for the upper bound. The pool is size-sorted, so the
    # scan can stop once no remaining subset could beat the best gain.
    rest = full
    ub = 0
    while rest:
        best_gain = 0
        best_mask = 0
        for m, sz in zip(pool, pool_sizes):
            if sz <= best_gain:
                break
            g = (m & rest).bit_count()
            if g > best_gain:
                best_gain = g
                best_mask = m
        rest &= ~best_mask
        ub += 1

    # Lower bound: the larger of a greedy packing and the prefix bound.
    pu = full
    pack = 0
    while pu:
        pack += 1
        pu &= neg_conflict[(pu & -pu).bit_length() - 1]
    lb = pack
    while prefix[lb] < u_count:
        lb += 1
    if lb >= ub:
        return ub

    # Depth-first search for a cover with exactly `depth` subsets.
    # Prunes: the packing bound recomputed on the uncovered mask, and
    # in the parent loop the prefix bound on each child (a child with
    # more elements than the largest depth-1 subsets can hold is dead
    # before the recursive call). The root call needs no prefix check
    # because lb already satisfies it, and children are filtered.
    def can(u, depth, cand=cand, neg_conflict=neg_conflict, prefix=prefix):
        # The branch element is also the first packing pick.
        e = (u & -u).bit_length() - 1
        pu = u & neg_conflict[e]
        cnt = 1
        while pu:
            cnt += 1
            if cnt > depth:
                return False
            pu &= neg_conflict[(pu & -pu).bit_length() - 1]
        cands = cand[e]
        if depth == 1:
            for nm in cands:
                if u & nm == 0:
                    return True
            return False
        nd = depth - 1
        cap = prefix[nd]
        for nm in cands:
            child = u & nm
            if child == 0:
                return True
            if child.bit_count() <= cap and can(child, nd):
                return True
        return False

    for k in range(lb, ub):
        if can(full, k):
            return k
    return ub


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = None
    for entry in sorted(os.listdir(in_dir)):
        if entry.endswith(".in"):
            name = entry
            break
    if name is None:
        return
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read()
    ints = list(map(int, data.split()))
    pos = 1
    answers = []
    for _ in range(ints[0]):
        u_count = ints[pos]
        m_count = ints[pos + 1]
        pos += 2
        raw = []
        raw_elems = []
        for _ in range(m_count):
            k = ints[pos]
            pos += 1
            el = ints[pos:pos + k]
            pos += k
            mask = 0
            for e in el:
                mask |= 1 << e
            raw.append(mask)
            raw_elems.append(el)
        answers.append(str(solve(u_count, raw, raw_elems)))
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        pass
    with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as fh:
        fh.write("\n".join(answers))
        fh.write("\n")


if __name__ == "__main__":
    main()
