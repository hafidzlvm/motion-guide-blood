# Motion Guide (port Blood, BELUM DIUJI)

Port dari https://github.com/cth9191/cpp-motion-guide (MIT). Belum pernah di-compile.
Ditulis mengikuti dokumentasi Blood (sintaks v0.0.19 dan seterusnya).

## Butuh
- Blood + Clang 16+ (https://blood-lang.org)
- FFmpeg dan Python 3 di PATH
- macOS 15+ Apple Silicon atau Linux x86-64/arm64. Windows masih eksperimental.

## Jalankan
    blood check
    python3 run.py starter --count 1     # tes cepat 1 frame
    python3 run.py starter
    python3 run.py alpine
    python3 run.py alpine --pass wire    # shaded | wire | depth | id

Hasil ada di renders/<film>/.

## Bedanya dengan versi asli
- CPU saja, satu thread (tanpa Metal / Direct3D 11), jadi jauh lebih lambat.
- Peluncur run.py tetap Python.
- Tidak disertakan: guide.py, mac_guide.py, doctor.py, tests, docs, prompt.
- Film baru: tambah fungsi stage, lalu daftarkan di main.blood dan run.py.

## Kalau error
Kirim seluruh output `blood check` ke chat untuk diperbaiki.
