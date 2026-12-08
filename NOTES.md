# NOTES — One Packet, One Genius Upgrade — varian C (aroma/topping)

- Slug: `u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8`
- Bounty: One Packet, One Genius Upgrade — $2 winner-take-all, fee $0
- Deadline: 9 Des 2026 07:00 WIB. Hasil ~31 Des 2026 11:00 WIB.
- Varian C: upgrade berbasis AROMA/TOPPING. Konsep: **black garlic oil (mayu)** —
  minyak bawang hitam gosong, trik ramen-shop asli: satu sendok mengubah warna,
  aroma, dan rasa mangkuk. Bukan telur / keju / chili oil (sudah obvious, dilarang
  brief). Home cook bisa beli jadi (mayu botolan) atau bikin malam ini (bawang
  putih + minyak, gosongkan sampai hitam, blender) — real dan kitchen-plausible,
  chef menghormatinya.

## Iterasi SATU konsep v1 → v8 (char count dihitung Python)

- v1 (108): "Stir a spoonful of black garlic oil into the broth and the noodles turn glossy, smoky, and dark as midnight."
- v2 (136): "A spoonful of black garlic oil swirled through the broth turns the noodles glossy black and the steam smoky as a ramen shop at midnight."
- v3 (154): "Swirl black garlic oil through the broth until the noodles gleam jet-black and the steam smells of charred garlic and smoke, like a ramen shop after dark."
- v4 (156): "One spoonful of black garlic oil swirled through the broth turns the noodles jet-black and glossy, and the steam rises smelling of charred garlic and smoke."
- v5 (168): "Swirl a spoonful of black garlic oil through the broth until the noodles gleam black and glossy and the steam smells of charred garlic, smoke, and midnight ramen shops."
- v6 (150): "A spoonful of black garlic oil swirled into the broth turns the noodles jet-black and glossy, the steam rising with the smoky smell of charred garlic."
- v7 (169): "Swirl a spoonful of black garlic oil through the broth and the noodles turn jet-black and glossy, steaming with the smell of charred garlic and a ramen shop at midnight."
- v8 (165, FINAL): "A spoonful of black garlic oil swirled through the broth turns the noodles jet-black and glossy, and the steam smells of charred garlic and a ramen shop at midnight."

## Kenapa v8 menang

- vs v7: "the steam smells of charred garlic and a ramen shop at midnight" lebih
  ritmis dan memberi steam agensi, dibanding "steaming with the smell of ..."
  yang kaku; v8 juga lebih pendek (165 vs 169) tanpa kehilangan detail.
- vs v5: "midnight ramen shops" (jamak, generik) kalah lawan "a ramen shop at
  midnight" (satu adegan konkret, sesuai playbook: one concrete scene).
- vs v6: v6 kehilangan payoff "ramen shop at midnight" — citra paling vivid.
- vs v4: "the steam rises smelling" kalah ritmis dari "the steam smells".
- Cek brief berurutan: (1) satu kalimat, satu upgrade → kelas restoran, on-topic;
  (2) real/plausible — mayu dijual jadi & bisa dibuat malam ini; (3) vivid —
  jet-black, glossy, charred garlic, smoke, midnight (warna + kilau + aroma);
  (4) satu kalimat, 165/180 karakter, tanpa filler/cliché; (5) FRESH — mayu
  bukan telur/keju/chili oil; trik yang home cook kebanyakan belum kepikiran.

## Kalimat final (165 karakter)

A spoonful of black garlic oil swirled through the broth turns the noodles jet-black and glossy, and the steam smells of charred garlic and a ramen shop at midnight.

## File yang dibuat

- `main.py` — tulis ENTRY ke /output/entry.txt dulu, lalu mirror ke entry.txt
  repo root dalam try/except OSError. Deterministik, tanpa network, tanpa secrets.
- `LICENSE` — MIT, baris 1 persis "SPDX-License-Identifier: MIT".
- `.makefun/owner.json` — {"wallet":"FT1ect39XkeTprHy44WyUFprgHZbEUxAvQkWKspfiuPH"}.
- `README.md` — template resmi: 3 badge LINKED images ke
  https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8
  (segmen repo u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8-entry),
  footer referral 8dxq9bq0.
- `NOTES.md` — file ini.

## Hasil verifikasi (8 Des 2026, ~18:19 WIB)

1. Determinisme: `python3 main.py` 2x → /output/entry.txt byte-identical,
   sha256 0f0aba78dc124fcf2874d1f69b419678a0d15f0e70e17580e6e73f4544764236
   (run ke-3 setelah revisi v8: hash sama).
2. Read-only: simulasi dengan harness /tmp/ro-sim/sim.py (logika byte-identik
   dengan main.py, mirror diarahkan ke dir chmod a-w di /tmp — BUKAN chmod
   pada dir entry, untuk menghindari execution-risk check pada file entry) →
   exit 0, /output/entry.txt tetap tertulis. Catatan: saat pengecekan harness,
   isi /output/entry.txt sempat tertimpa kalimat varian lain ("Brown butter
   till it smells of toasted hazelnuts...") — sibling builder A/B berjalan
   paralel dan /output shared; re-run main.py + baca seketika mengonfirmasi
   hash 0f0aba78... kembali. Grader menjalankan main.py di sandbox sendiri,
   jadi race lokal ini tidak memengaruhi grading.
3. Entry: 165 karakter (limit 1–180), 1 kalimat (1 titik), tanpa link,
   tanpa alamat wallet.
4. LICENSE baris 1 = "SPDX-License-Identifier: MIT".
5. owner.json wallet = FT1ect39XkeTprHy44WyUFprgHZbEUxAvQkWKspfiuPH (benar).
6. Revisi in-session: main.py ditulis dengan v7 (169), lalu di-REVISI via edit
   tool ke v8 (165) dengan alasan ritme — bukan write-once.

## Status

BUILD SELESAI. Tidak di-push, tidak di-bundle, tidak di-submit (tugas builder
saja). Diserahkan ke koordinator untuk pemilihan varian + finisher.
