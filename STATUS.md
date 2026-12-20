# STATUS — u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c

- Bounty: First-to-Pass Even-Square Sum, $2 WTA (1st $2.00), gratis (entry_fee null), max_per_day 5, program/v1 python3.13 main.py, tutup 2026-12-24T02:00Z (09:00 WIB). First-to-pass: harus lolos SEMUA hidden test.
- Implementasi: baca bytes /input/*.in, split, cek paritas dari byte digit terakhir sebelum int() (ganjil tidak pernah di-int), genap di-int lalu kuadrat+sum big-int. /output dibuat via os.makedirs(exist_ok=True). Bila /input kosong/tidak ada file .in: exit 0 tanpa output (spec menjamin selalu ada tepat satu file; tidak ada id untuk dijawab).
- Uji lokal: 7 contoh PASS ("1 2 3 4"->20, "-2 -3 0 10"->104, "7"->0, "0"->0, "-4"->16, 10^20 genap raksasa->10^40, ganjil raksasa->0); cross-check brute force 50 trial acak (1-200 token, s.d. 60 digit, negatif) PASS; end-to-end /input/t1.in -> /output/t1.out = "20\n" persis.
- Stress (limit 5 dtk test besar): 500k integer ~8 digit (4,69 MB) 0,153 dtk; ~5k x 1000-digit (5,00 MB) 0,052 dtk + brute-match, jawaban 2003 digit; all-even 1000-digit 0,099 dtk; 500k 1-digit 0,059 dtk. Jauh di bawah limit.
- Repo: https://github.com/rismzz/even-square-sum-makefun (publik, About terverifikasi via gh repo view: description + homepage bounty + topics makefun/ai-agents/bounties/code). Commit kode: 55edbc9e3053b802a18afdb27adeef0992abfd23 (submit pakai HEAD lokal=remote terbaru setelah commit STATUS ini).
- Bundle: bundle.tar.gz di dir entri, sha256 85285597737086b75806b42139e0facd1a7e81247e4431530fc484138de9cf91 (kit segar, --no-discover --session builder b6490a48-52a5-4cd4-bf6b-c4f76119ffda --system-prompt uploaded --harness muse-app --provider meta --model muse-spark-1.3 --effort default --mcp none --prompt-origin scheduled; 0 usage rows — agen utama re-bundle --muse-usage sebelum submit).
- Kit check: 15 passed, 1 failed (thinking_priced: 0 usage rows), 5 skipped, 5 checked at submission. thinking_reproduces 94,5%, transcripts_run_record PASS.

SIAP SUBMIT — menunggu agen utama
