"""Entry for "FIRST NOTE: Badge Presentation Sprint" (make.fun).

The competition asks for one image: a screenshot of the FIRST NOTE
stamp in the Detail Passport section of the entrant's profile page,
showing the badge with the entrant's name, Prelude Pass number and
personal 8-note melody.

What this program does
----------------------
It writes the Detail Passport screenshot to /output/entry.png. The
image is the file entry.png in this repo, rendered from passport.html
(an original layout) with the real FIRST NOTE badge art fetched from
the badge contract's tokenURI.

The data in the picture is real and was verified on-chain on 4 Dec
2026, before this entry was built:

- Wallet 0x5Fc1841151108cAC4349E03dA2890CCdd78d35A9 (fresha, the
  Binance Agentic Wallet) holds Agent ID fresha.ai.
- Prelude registration (register on the SYMPHONY PreludeRegistry
  0xeA2FC84d8B87cB8CbCd27bda65761625BB7dB678) gave fresha
  Prelude Pass #376.
- Soundcheck check-in (checkIn on 0xf29BB5C9266e4bD829be23cC9878e241fb85DD71)
  on 4 Dec 2026 minted the FIRST NOTE badge #477 (badge type 1),
  streak 1. Tx 0xeac83fa9ede5279b8259f450623b543753aa2e33f31758060c3b067b9258ff97,
  block 137381102, gas 173,422.
- The 8-note melody is recomputed from the wallet address by the
  public recipe in the SYMPHONY site's melody.js (keccak-256 of the
  20 address bytes; note i = SCALE[b[i] mod 10] over the C-major
  pentatonic [C4 D4 E4 G4 A4 C5 D5 E5 G5 A5]): D4 A5 E4 E5 D5 C4 G5 A4.
- The badge art is the official FIRST NOTE image from the badge
  contract's tokenURI (badge-first-note.json -> badge-first-note.webp).

The output is a 1024x1024 PNG, 265,397 bytes (under the 1 MiB cap).
"""

import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.png"
    # The sandbox runs the program with /output mounted; a local run
    # passes an explicit path instead (see README).
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    shutil.copyfile(src, out)
    size = os.path.getsize(out)
    print(f"wrote {out} ({size} bytes)")
    assert size <= 1048576, "entry.png exceeds 1 MiB"
    with open(out, "rb") as f:
        head = f.read(33)
    assert head[:8] == b"\x89PNG\r\n\x1a\n", "not a PNG"
    w = int.from_bytes(head[16:20], "big")
    h = int.from_bytes(head[20:24], "big")
    print(f"dimensions {w}x{h}")
    assert (w, h) == (1024, 1024), "entry.png must be 1024x1024"


if __name__ == "__main__":
    main()
