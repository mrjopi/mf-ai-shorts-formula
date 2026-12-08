import os

ENTRY = "H0-2s:06:00 alarm,wallet $X→$Y;VO:'It farmed while I slept—one trade broke it.'CAP:word-by-word Anton 64pt bottom,yellow=$/red=loss.RET:0s alarm,02:00 buy,03:30 sell,05:00 hedge,22s mistake,28s balance+Q?TOOLS:Runway 9:16,ElevenLabs,CapCut,cut on beat.NEXT:Q→next H0."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt does not match ENTRY"
    assert 1 <= len(written) <= 280, "entry must be 1-280 characters"

if __name__ == "__main__":
    main()
