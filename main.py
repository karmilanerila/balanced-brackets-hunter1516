import os, glob

OPEN = {40: 41, 91: 93, 123: 125}
CLOSE = {41, 93, 125}
DELETE = bytes(b for b in range(256) if b not in (40,41,91,93,123,125))

def verdict(line: bytes) -> bool:
    stack = []
    for b in line.translate(None, DELETE):
        if b in OPEN:
            stack.append(OPEN[b])
        elif b in CLOSE:
            if not stack or stack.pop() != b:
                return False
    return not stack

def main() -> None:
    inputs = sorted(glob.glob("/input/*.in"))
    local = not inputs
    if local:
        inputs = sorted(glob.glob("input/*.in"))
    for path in inputs:
        with open(path, "rb") as fh:
            data = fh.read()
        if data == b"":
            lines = []
        else:
            lines = data.split(b"\n")
            if data.endswith(b"\n"):
                lines.pop()
        out = b"\n".join(b"true" if verdict(line) else b"false" for line in lines)
        if lines:
            out += b"\n"
        name = os.path.basename(path)[:-3] + ".out"
        outdir = "output" if local else "/output"
        os.makedirs(outdir, exist_ok=True)
        with open(os.path.join(outdir, name), "wb") as fh:
            fh.write(out)

if __name__ == "__main__":
    main()
