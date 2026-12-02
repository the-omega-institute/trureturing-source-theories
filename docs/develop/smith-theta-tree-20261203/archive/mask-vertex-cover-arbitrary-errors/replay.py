"""Exact stretched-mask replay. Python 3.10+, standard library only."""
from collections import defaultdict
from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations, product
from math import comb, prod
from pathlib import Path
import sys

sys.dont_write_bytecode = True
SOURCE = Path("/Users/macstudio/omega/research/crossdomain-open-anchor-01a1da1d/masked-integral-css-holonomy-20261123/prime-power-odd-gain-complexity/bounded-degree-uniform-maxcut/robust-optimization-20261125/replay.py")
spec = spec_from_file_location("prior_replay", SOURCE)
prior = module_from_spec(spec)
spec.loader.exec_module(prior)


def stretched(n, input_edges, t):
    gains = {}
    chains = []
    size = 2 * n

    def add(u, v, gain=0):
        e = prior.edge(u, v)
        assert e not in gains
        gains[e] = gain if u < v else -gain
        return e

    def path(u, v, length, gain):
        nonlocal size
        vertices = [u, *range(size, size + length - 1), v]
        size += length - 1
        links = [add(a, b, gain if i == 0 else 0)
                 for i, (a, b) in enumerate(zip(vertices, vertices[1:]))]
        chains.append(links)

    vertical = [add(n + v, v) for v in range(n)]
    for u, v in input_edges:
        path(u, v, t, 1)
        path(u, v, t + 1, 0)
        path(n + u, n + v, t, 0)
        path(n + u, n + v, t + 1, 1)

    # Each component has at least one private alternate vertex.
    graph = prior.adjacency(size, gains)
    unseen = set(range(size))
    anchors = []
    while unseen:
        root = min(unseen)
        unseen.remove(root)
        component = [root]
        for u in component:
            for v in graph[u]:
                if v in unseen:
                    unseen.remove(v)
                    component.append(v)
        anchors.append(next(v for v in component if v >= 2 * n))
    bridges = [add(a, b) for a, b in zip(anchors, anchors[1:])]
    forced = [e for chain in chains for e in chain]
    assert max(map(len, prior.adjacency(size, gains))) <= 7
    prior.spanning_tree(size, [e for e, gain in gains.items() if gain == 0])
    return size, gains, vertical, forced, chains, bridges


def replay_counts(n, input_edges, t, primes):
    size, gains, vertical, forced, chains, bridges = stretched(n, input_edges, t)
    indices = {e: 1 << i for i, e in enumerate(gains)}
    groups = chains + [[e] for e in vertical + bridges]
    group_masks = [sum(indices[e] for e in group) for group in groups]
    lengths = [len(group) for group in groups]
    cycles = prior.all_simple_cycles(size, gains)
    grouped = []
    for cycle, gain in cycles:
        assert all((cycle & mask) in (0, mask) for mask in group_masks)
        grouped.append((tuple(i for i, mask in enumerate(group_masks) if cycle & mask), gain))
    covers = [bits for bits in range(1 << n)
              if all(bits & ((1 << u) | (1 << v)) for u, v in input_edges)]
    tau = min(bits.bit_count() for bits in covers)
    threshold = 2*t + 1
    chain_count = len(chains)
    for p in primes:
        nonzero = sorted((indices for indices, gain in grouped if gain % p),
                         key=lambda inds: sum(lengths[i] for i in inds))
        # A count vector represents exactly product_i binom(length_i, count_i)
        # distinct physical edge subsets. Every physical simple cycle contains
        # an entire group or none of it, including the degree-two paths.
        checked = feasible = vectors = 0
        optimum = len(gains)
        multiplicities = [[comb(length, k) for k in range(length+1)] for length in lengths]
        for counts in product(*(range(length+1) for length in lengths)):
            vectors += 1
            weight = prod(multiplicities[i][k] for i, k in enumerate(counts))
            checked += weight
            actual = all(sum(counts[i] for i in inds) >= threshold for inds in nonzero)
            predicted = (counts[:chain_count] == tuple(lengths[:chain_count])
                         and all(counts[chain_count+u] or counts[chain_count+v]
                                 for u, v in input_edges))
            assert actual == predicted, (input_edges, t, p, counts)
            if actual:
                feasible += weight
                optimum = min(optimum, sum(counts))
        assert checked == 1 << len(gains)
        assert feasible == len(covers) * (1 << len(bridges))
        assert optimum == 2 * len(input_edges) * threshold + tau
        print(f"fixed J={input_edges}, t={t}, p={p}: {len(gains)} physical edges, "
              f"{len(cycles)} cycles, {len(nonzero)} unbalanced, {vectors} count vectors, "
              f"{checked} subsets represented exactly, {feasible} feasible, tau={tau}, P={optimum}",
              flush=True)


def replay_adaptive(n, input_edges, t, p, k):
    """Check all q-ary F transcripts up to translation by a compatible word.

    Each path is oriented from u to v, with constant residue. A word of
    weight <=2t has at most two nonzero paths, since each has length >=t.
    Enumerate these supports and all their values independently; require
    upper/lower divergence to sum to zero at each base vertex, which is
    necessary and sufficient for the vertical path coefficients.
    """
    q = p ** k
    m = len(input_edges)
    width = 2*m*(2*t+1)
    zero = (0,) * width
    lengths = [t,t+1,t,t+1] * m
    candidates = []
    for support_size in range(3):
        for support in combinations(range(4*m), support_size):
            if sum(lengths[i] for i in support) > 2*t:
                continue
            for residues in product(range(1,q), repeat=support_size):
                paths = [0]*(4*m)
                for i, value in zip(support, residues):
                    paths[i] = value
                upper = [0]*n
                lower = [0]*n
                target = 0
                for i, (u,v) in enumerate(input_edges):
                    a,b,c,d = paths[4*i:4*i+4]
                    upper[u] += a+b
                    upper[v] -= a+b
                    lower[u] += c+d
                    lower[v] -= c+d
                    target += a+d
                if any((x+y)%q for x,y in zip(upper,lower)):
                    continue
                word = tuple(v for value,length in zip(paths,lengths) for v in (value,)*length)
                candidates.append((word, target%p, tuple(x%q for x in upper)))
    assert (zero, 0, (0,)*n) in candidates
    # The all-zero input can generate every transcript enumerated here.
    # Translating a general transcript by an arbitrary compatible ideal word
    # gives one of these. Every compatible difference has weight <=2t.
    transcripts = ambiguous = 0
    for errors in range(t+1):
        for support in combinations(range(width), errors):
            for values in product(range(1,q), repeat=errors):
                received = [0]*width
                for i, v in zip(support, values):
                    received[i] = v
                compatible = [(word, target, vertical) for word, target, vertical in candidates
                              if sum(a != b for a,b in zip(word, received)) <= t]
                transcripts += 1
                targets = {target for _,target,_ in compatible}
                if len(targets) <= 1:
                    continue
                ambiguous += 1
                assert all(sum(a != b for a,b in zip(word,received)) == t
                           for word,_,_ in compatible)
                # Any different-target pair locates a unique input edge.
                a = compatible[0]
                b = next(row for row in compatible if row[1] != a[1])
                delta = {i for i,(x,y) in enumerate(zip(a[0],b[0])) if x != y}
                matching = []
                for i,(u,v) in enumerate(input_edges):
                    start = i*(4*t+2)
                    direct = set(range(start,start+t)) | set(range(start+2*t+1,start+3*t+1))
                    if delta == direct:
                        matching.append((u,v))
                assert len(matching) == 1
                for vertex in matching[0]:
                    target_at_symbol = defaultdict(set)
                    for _,target,vertical in compatible:
                        target_at_symbol[vertical[vertex]].add(target)
                    assert all(len(s) == 1 for s in target_at_symbol.values())
    assert transcripts == sum(comb(width,e)*(q-1)**e for e in range(t+1))
    print(f"adaptive J={input_edges}, t={t}, q={q}: {len(candidates)} nearby ideal words, "
          f"{transcripts} translated transcripts, {ambiguous} ambiguous resolved by one vertical", flush=True)


def replay_homology(n, input_edges, t, p, k):
    def mask(n, edges):
        return stretched(n, edges, t)[:4]
    prior.make_mask = mask
    print(f"integral stretched J={input_edges}, t={t}", flush=True)
    prior.integral_homology(*prior.make_complex(n, input_edges, p, k), p, k)


if __name__ == "__main__":
    edge = [(0,1)]
    path = [(0,1),(1,2)]
    triangle = [(0,1),(0,2),(1,2)]
    disconnected = [(0,1),(2,3)]
    for t in (1,2,3,5):
        replay_counts(2, edge, t, (3,5))
    for t in (1,2):
        replay_counts(3, path, t, (3,5))
    replay_counts(3, triangle, 1, (3,5))
    replay_counts(4, disconnected, 2, (3,))
    for n, edges, t, p, k in ((2,edge,2,3,2),(2,edge,3,5,2),
                               (3,path,2,3,3),(4,disconnected,2,3,2)):
        replay_homology(n, edges, t, p, k)
    for n, edges, t, p, k in ((2,edge,1,3,2),(2,edge,2,3,2),
                               (3,path,2,3,2),(4,disconnected,2,3,2),
                               (2,edge,1,5,2),(3,triangle,2,3,2)):
        replay_adaptive(n, edges, t, p, k)
    print("ALL REPLAY ASSERTIONS PASSED", flush=True)
