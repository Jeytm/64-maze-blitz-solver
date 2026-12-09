"""64-Maze Blitz solver: shortest 4-directional path per maze, or -1.

Reads the single batch file in /input and writes one answer line per maze
to /output/<same id>.out. Pure stdlib, Python 3.13.

Speed design: each maze is flattened into one bytes object padded with a
wall border, so every neighbour index is valid without bounds checks. A
bytearray marks walls (1) and visited cells (1); a layer-by-layer BFS over
a plain list queue (head/tail indices, no deque) then costs one bytearray
lookup per neighbour, and the first layer that reaches the goal holds the
shortest distance.

One extra trick: a short probe BFS from 'E' (at most 256 pops) runs first.
If 'E' sits in a small walled pocket, the probe exhausts its component and
answers -1 at once, instead of the main search flooding the whole open
area. If the probe neither finds 'S' nor exhausts, the main BFS from 'S'
runs as usual; the probe's cost is bounded and tiny.
"""

import os

# bytes.translate table: '#' (35) -> 1, everything else -> 0.
_WALL = bytes(1 if i == 35 else 0 for i in range(256))

_INPUT_DIR = "/input"
_OUTPUT_DIR = "/output"

# Pops the E-side probe may spend before giving up to the main search.
_PROBE_CAP = 256


def _bfs(flat, width, start, goal, cap):
    """Layer BFS on the padded flat grid. Returns the distance start->goal,
    -1 if goal is unreachable, or None if the pop cap was hit first."""
    seen = bytearray(flat.translate(_WALL))
    seen[start] = 1
    queue = [start]
    append = queue.append
    head = 0
    tail = 1
    dist = 0
    done = 0
    w = width
    # The pop cap is enforced at layer boundaries only: it is a performance
    # bound, not a correctness one (finding the goal or exhausting the
    # component stays exact either way), so the hot loop skips a check.
    while head < tail and done < cap:
        dist += 1
        stop = tail
        while head < stop:
            x = queue[head]
            head += 1
            done += 1
            y = x - 1
            if not seen[y]:
                if y == goal:
                    return dist
                seen[y] = 1
                append(y)
                tail += 1
            y = x + 1
            if not seen[y]:
                if y == goal:
                    return dist
                seen[y] = 1
                append(y)
                tail += 1
            y = x - w
            if not seen[y]:
                if y == goal:
                    return dist
                seen[y] = 1
                append(y)
                tail += 1
            y = x + w
            if not seen[y]:
                if y == goal:
                    return dist
                seen[y] = 1
                append(y)
                tail += 1
    if head >= tail:
        return -1
    return None


def solve_one(flat, width, start, goal):
    probe = _bfs(flat, width, goal, start, _PROBE_CAP)
    if probe is not None:
        return probe
    return _bfs(flat, width, start, goal, 1 << 62)


def main():
    names = os.listdir(_INPUT_DIR)
    name = names[0]
    with open(os.path.join(_INPUT_DIR, name), "rb") as f:
        data = f.read()
    lines = data.split(b"\n")
    pos = 0
    total = int(lines[pos])
    pos += 1
    out = []
    append = out.append
    for _ in range(total):
        dims = lines[pos].split(b" ")
        pos += 1
        r = int(dims[0])
        c = int(dims[1])
        w = c + 2
        # Padded flat grid: a wall row on top and bottom, '#' on each side.
        border = b"#" * w
        parts = [border]
        for i in range(r):
            parts.append(b"#" + lines[pos] + b"#")
            pos += 1
        parts.append(border)
        flat = b"".join(parts)
        start = flat.find(b"S")
        goal = flat.find(b"E")
        append(str(solve_one(flat, w, start, goal)))
    os.makedirs(_OUTPUT_DIR, exist_ok=True)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(_OUTPUT_DIR, out_name), "wb") as f:
        f.write("\n".join(out).encode("ascii"))
        f.write(b"\n")


if __name__ == "__main__":
    main()
