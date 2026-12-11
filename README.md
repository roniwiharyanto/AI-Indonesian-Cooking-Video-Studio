# AI Indonesian Cooking Video Studio PRO v1.0

Aplikasi web lokal untuk membantu produksi video tutorial masakan Indonesia.

## Kebutuhan
- Windows 10/11
- Python 3.10 atau lebih baru
- Internet untuk instalasi dependency pertama kali
- Google Flow/CapCut digunakan secara manual melalui browser/aplikasi masing-masing

## Instalasi
1. Ekstrak ZIP ke `D:\AI_Tools\AI_Indonesian_Cooking_Video_Studio_PRO_v1_0`
2. Instal Python 3.10+ dari https://www.python.org/downloads/
3. Saat instalasi Python, centang `Add Python to PATH`.
4. Klik dua kali `run.bat`.
5. Tunggu instalasi Streamlit selesai.
6. Browser akan membuka alamat lokal Streamlit (umumnya http://localhost:8501).

## Alur penggunaan
1. Buat Project.
2. Recipe Studio: pilih resep contoh atau masukkan nama.
3. Storyboard Studio: generate storyboard.
4. AI Prompt Studio: salin prompt image dan video ke layanan AI.
5. Female Voice Studio: buat naskah dan subtitle.
6. Gunakan CapCut untuk merekam/menghasilkan suara, menyusun video, dan export.
7. Production Tracker: tandai pekerjaan.
8. Export Project: unduh ZIP paket produksi.

## Data dan backup
- Database: `data/cooking_studio.db`
- Backup: salin folder `data` secara berkala.
- ZIP project dapat diunduh dari menu Export Project.

## Catatan V1.0
- Aplikasi tidak membuat file video/audio AI secara langsung.
- Aplikasi menghasilkan resep draft, storyboard, prompt, naskah, SRT, tracker, dan paket ZIP.
- Google Flow, generator gambar, dan CapCut tetap dijalankan manual.
- Resep selain contoh bawaan adalah kerangka awal dan wajib dilengkapi serta diverifikasi.
- Hak penggunaan, watermark, kuota gratis, dan lisensi tiap layanan harus diperiksa sebelum publikasi.
