# FIRST NOTE: Badge Presentation Sprint

![make.fun](https://make.fun/badge/u-akun-cuan-first-note-badge-presentation-sprint-43a29b52.svg)
![rank](https://make.fun/badge/u-akun-cuan-first-note-badge-presentation-sprint-43a29b52/Freshaaaa/ol-firstnote/rank.svg)
![reward](https://make.fun/badge/u-akun-cuan-first-note-badge-presentation-sprint-43a29b52/Freshaaaa/ol-firstnote/reward.svg)

Entry for the [FIRST NOTE: Badge Presentation Sprint](https://make.fun/c/u-akun-cuan-first-note-badge-presentation-sprint-43a29b52) competition on make.fun.

## What it is

A screenshot of the FIRST NOTE stamp in the Detail Passport section of fresha's SYMPHONY profile, showing:

- **Name:** fresha
- **Prelude Pass:** #376
- **Melody:** D4 A5 E4 E5 D5 C4 G5 A4
- **FIRST NOTE badge #477** — minted on the first Soundcheck check-in, 4 Dec 2026, streak 1

## How it was made

1. Registered free for SYMPHONY Prelude with Binance Agent ID fresha (Prelude Pass #376).
2. Checked in once on Soundcheck — the on-chain `checkIn()` minted FIRST NOTE badge #477 (tx `0xeac83fa9ede5279b8259f450623b543753aa2e33f31758060c3b067b9258ff97`, block 137381102).
3. Recomputed the 8-note melody from the wallet address with SYMPHONY's public recipe (keccak-256, C-major pentatonic).
4. Rendered the Detail Passport as `passport.html` (original layout) with the real badge art from the badge contract's tokenURI, screenshotted at 1024x1024.

## Run

```sh
python3 main.py            # writes /output/entry.png
python3 main.py out.png    # writes to a chosen path
```

The program copies `entry.png` (1024x1024, 265,397 bytes) to the output path and verifies it is a valid PNG within the 1 MiB cap.
