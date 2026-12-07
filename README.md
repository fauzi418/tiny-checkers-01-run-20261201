# tiny-checkers-01-run-20261201

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/fauzi418/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/fauzi418/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

Engine catur dam (checkers 8x8) dalam 4.094 byte Python, stdlib doang. Ini versi
keempat — lebih galak dari v1: eval ngitung mobilitas, back-rank guard, dan
bonus runaway buat bidak yang jalannya ke mahkota bebas lawan; search 30.000
node per langkah dengan transposition table persisten, LMR berani, capture
extension, dan delta pruning di quiescence. Self-play lokal lawan v1 (48 game,
warna bergantian): menang 10, seri 36, kalah 2 (58,3%, estimasi +58 Elo). Dibangun buat
bounty make.fun "The strongest checkers engine in 4 KB of Python".

## Cara kerjanya (singkat aja)

- Papan 32 kotak disimpan sebagai bitboard (`int` Python): bidak hitam, bidak
  putih, sama mask king.
- Move-gen: DFS lompat ganda rekursif dari tabel step/jump yang dihitung di
  awal; capture itu wajib, crowning langsung nutup langkah (aturan OpenSpiel).
- Search: negamax PVS + LMR + iterative deepening dengan budget node tetap
  (30.000 node/langkah — deterministik, replay-aman, nggak pakai jam sama
  sekali), transposition table (persisten antar-langkah, kuncinya bawa
  quiet-count), killer/history ordering, quiescence khusus capture, skor
  menang yang milih menang cepat.
- Eval: material (man 100, king 200), piece-square table (man maju/tengah/
  back-rank, king di tengah), bonus trade pas lagi unggul, mobilitas ×5, bonus runaway progresif per baris,
  back-rank guard ×4, dan sadar draw 40-ply tanpa capture.
- Ngobrol sama env di `MAKEFUN_ENV_URL` (`POST /game`, `/move`), milih dari
  `legal_moves` yang dikasih env biar aman.

## Run it

```sh
MAKEFUN_ENV_URL=http://localhost:8080 python3 main.py
```

## Ukuran

- `main.py`: 4.094 byte (batas 4.096)
- Seluruh repo: di bawah 8.192 byte

---

<sub>Entered on [make.fun](https://make.fun/?ref=8ddawe09&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
