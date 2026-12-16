<div align="center">

<img src="assets/hero-id.jpg" alt="RimWorld Bahasa Indonesia" width="100%">

# RimWorld Bahasa Indonesia

**Terjemahan Bahasa Indonesia untuk Core, Royalty, Biotech, Odyssey, Ideology, dan Anomaly.**

<p>
  <img src="https://img.shields.io/badge/RimWorld-1.6%20%7C%201.7-blue?style=for-the-badge&logo=steam" alt="RimWorld 1.6 / 1.7">
  <img src="https://img.shields.io/badge/Bahasa-Indonesia-red?style=for-the-badge" alt="Bahasa Indonesia">
  <img src="https://img.shields.io/github/actions/workflow/status/Alkirhmdni/Rimworld-indonesian-translation/validate.yml?branch=main&label=Validasi&style=for-the-badge" alt="CI validasi">
  <img src="https://img.shields.io/github/v/release/Alkirhmdni/Rimworld-indonesian-translation?style=for-the-badge&label=Rilis" alt="Rilis terbaru">
  <img src="https://img.shields.io/github/downloads/Alkirhmdni/Rimworld-indonesian-translation/total?style=for-the-badge&label=Unduhan" alt="Total unduhan">
  <img src="https://img.shields.io/github/license/Alkirhmdni/Rimworld-indonesian-translation?style=for-the-badge" alt="Lisensi MIT">
</p>

<p>
  <a href="../../releases/latest"><strong>⬇️ Unduh rilis terbaru</strong></a>
  &nbsp;•&nbsp;
  <a href="#-cara-pemasangan"><strong>📦 Cara pasang</strong></a>
  &nbsp;•&nbsp;
  <a href="GLOSSARY.md"><strong>📖 Glosarium</strong></a>
  &nbsp;•&nbsp;
  <a href="../../issues"><strong>🐛 Laporkan masalah</strong></a>
</p>

</div>

---

## ✨ Kenapa terjemahan ini?

| | | |
|:---:|:---:|:---:|
| 🎮 **Core + 5 DLC**<br>Royalty, Biotech, Odyssey, Ideology, Anomaly | 📝 **31.000+ entri**<br>Label, deskripsi, UI, backstory, quest | ✅ **Validasi otomatis**<br>XML, placeholder, key duplikat |
| 🧩 **Glosarium konsisten**<br>Istilah sama lintas DLC | 🚀 **Siap pakai**<br>Mod pack atau pasang manual | 🔄 **CI aktif**<br>Setiap push dan PR diperiksa |

---

## 📚 Daftar isi

- [Tentang](#-tentang)
- [Galeri](#-galeri)
- [Status dan validasi](#-status-dan-validasi)
- [Statistik terjemahan](#-statistik-terjemahan)
- [Cakupan terjemahan](#-cakupan-terjemahan)
- [Struktur repo](#-struktur-repo)
- [Cara pemasangan](#-cara-pemasangan)
- [Catatan terjemahan](#-catatan-terjemahan)
- [Kontribusi](#-kontribusi)
- [Kredit dan pemilik game](#-kredit-dan-pemilik-game)
- [Lisensi](#-lisensi)
- [Riwayat](#-riwayat)

---

## 🎯 Tentang

Proyek ini menerjemahkan teks **RimWorld** ke Bahasa Indonesia: label dan deskripsi
item, bangunan, trait, dan event; teks antarmuka; backstory pawn; quest dan surat;
deskripsi seni/kisah (tale); serta daftar kata pembentuk nama.

Struktur folder mengikuti format repo lokalisasi resmi Ludeon, sehingga mudah
dipasang sebagai mod maupun secara manual per DLC.

Halaman resmi permainan: <https://rimworldgame.com>

---

## 🖼️ Galeri

| Key art RimWorld | Preview mod |
|:---:|:---:|
| <img src="assets/rimworld.jpg" alt="Key art RimWorld" width="420"> | <img src="About/Preview.png" alt="Preview mod Bahasa Indonesia" width="220"> |
| *RimWorld* © Ludeon Studios | Tampilan paket mod di menu Mods |

---

## ✅ Status dan validasi

Repo ini diverifikasi secara **statis** pada **15 Desember 2026**:

| Pemeriksaan statis | Hasil |
|---|---:|
| File XML dapat di-parse *(1.187 DLC + `LanguageInfo.xml`)* | **1.188 / 1.188** |
| Key duplikat dalam satu file | **0** |
| Newline/tab literal di nilai | **0** |
| Kurung kurawal `{ }`, `[ ]`, tag `(*Tag)` & `<color>` tidak valid | **0** |
| Komentar `<!-- EN: ... -->` bermasalah | **0** |

Jalankan sendiri:

```bash
python3 tools/validate.py
```

Workflow CI ada di `.github/workflows/validate.yml` dan berjalan otomatis pada
setiap push ke `main` serta pull request.

> Laporan **Generate translation report** bawaan game tidak diklaim di sini karena
> hasilnya bergantung pada versi game, DLC yang aktif, dan mod lain. Jalankan di
> dalam game untuk memeriksa hasil akhir.

### String yang identik dengan bahasa Inggris

Sebagian entri memang sama dengan bahasa Inggris dan **bukan** kekurangan terjemahan:
format seperti `{0} {1}`, singkatan, nama diri, nama model mekanoid, nama ilmiah, dan
kata serapan seperti *normal*, *total*, *ultra*. Jumlahnya dapat dihitung ulang dari
repo: **123 entri Keyed** dan **540 entri DefInjected**.

---

## 📊 Statistik terjemahan

| Bagian | File XML | DefInjected | Keyed | Strings |
|---|---:|---:|---:|---:|
| **Core** | 181 | 10.889 | 4.897 | 70 file |
| **Royalty** | 146 | 1.571 | 307 | — |
| **Biotech** | 206 | 2.812 | 974 | 1 file |
| **Odyssey** | 193 | 2.488 | 359 | — |
| **Ideology** | 284 | 3.680 | 916 | — |
| **Anomaly** | 177 | 2.213 | 769 | 2 file |
| **Total** | **1.187** | **23.653** | **8.222** | **73 file** |

Varian opsional yang belum semuanya diterjemahkan antara lain `titleFemale` /
`titleShortFemale` pada backstory, label `Blueprint_` / `Frame_` / `Corpse_` implisit,
resep `Administer_*` / `Make_Apparel_*` implisit, serta `labelPlural` dan life stage
hewan. Game akan memakai fallback untuk entri yang tidak ada.

Semua DLC resmi RimWorld (Core, Royalty, Biotech, Odyssey, Ideology, Anomaly)
sudah termasuk dalam repo ini. Entri yang hanya muncul bila DLC tertentu aktif
akan tampil Bahasa Inggris dari game bila DLC tersebut tidak kamu miliki.

---

## 🧩 Cakupan terjemahan

- **DefInjected** — label, deskripsi, dan field teks pada def (ThingDef, TraitDef,
  HediffDef, ResearchProjectDef, QuestScriptDef, TaleDef, SkillDef, PawnKindDef, dll.)
- **Keyed** — string antarmuka, menu, opsi, pesan, dan surat dari kode game
- **Strings** — daftar kata untuk generator nama pawn/faksi/kota, deskripsi seni,
  dan teks prosedural
- File bahasa disertai `LanguageInfo.xml` dan `LangIcon.png` dengan kredit penerjemah

---

## 🗂️ Struktur repo

```
.
├── Core/            # DefInjected/  Keyed/  Strings/
├── Royalty/         # DefInjected/  Keyed/
├── Biotech/         # DefInjected/  Keyed/  Strings/
├── Odyssey/         # DefInjected/  Keyed/
├── Ideology/        # DefInjected/  Keyed/
├── Anomaly/         # DefInjected/  Keyed/  Strings/
├── About/           # About.xml  Preview.png (metadata mod)
├── assets/          # hero-id.jpg  rimworld.jpg  social-preview.jpg
├── tools/           # validate.py  build_pack.py
├── .github/         # workflow validasi
├── LanguageInfo.xml
├── LangIcon.png
├── README-ID.txt
└── README.md
```

---

## 📦 Cara pemasangan

Ada dua cara: sebagai **mod** (paling mudah, disarankan) atau **manual** per folder
DLC. Pasang **salah satu saja**, jangan keduanya sekaligus.

### A. Pasang sebagai mod (disarankan)

1. Unduh zip dari halaman [**Releases**](../../releases/latest), atau bangun sendiri:
   ```bash
   python3 tools/build_pack.py --zip
   ```
   Hasilnya ada di `build/RimWorld-Indonesian-Language-Pack.zip`.
2. Ekstrak zip sehingga kamu mendapatkan folder `RimWorld-Indonesian-Language-Pack/`.
3. Salin folder itu ke folder **Mods** RimWorld.
4. Buka game → **Mods** → aktifkan **RimWorld Indonesian Language Pack** →
   tutup dan restart game.
5. Pilih **Bahasa Indonesia** di *Options > Language*.

Pack mod berisi gabungan Core, Royalty, Ideology, Biotech, Anomaly, dan Odyssey dalam satu paket,
dengan `supportedVersions` untuk RimWorld **1.6** dan **1.7**.

### B. Pasang manual per folder DLC

Salin setiap folder DLC yang kamu miliki ke folder bahasa Indonesia pada instalasi game:

```text
<folder game>/Data/Core/Languages/Indonesian/       ← isi folder Core/ di repo ini
<folder game>/Data/Royalty/Languages/Indonesian/    ← isi folder Royalty/ di repo ini
<folder game>/Data/Ideology/Languages/Indonesian/   ← isi folder Ideology/ di repo ini
<folder game>/Data/Biotech/Languages/Indonesian/    ← isi folder Biotech/ di repo ini
<folder game>/Data/Anomaly/Languages/Indonesian/    ← isi folder Anomaly/ di repo ini
<folder game>/Data/Odyssey/Languages/Indonesian/    ← isi folder Odyssey/ di repo ini
```

Lalu salin `LanguageInfo.xml` dan `LangIcon.png` ke
`<folder game>/Data/Core/Languages/Indonesian/`.

Aktifkan DLC yang kamu miliki, pilih **Bahasa Indonesia** di *Options > Language*,
lalu restart game.

---

## 📝 Catatan terjemahan

Glosarium lengkap (Core, Royalty, Ideology, Biotech, Anomaly, Odyssey), aturan gaya bahasa, dan
placeholder ada di [**GLOSSARY.md**](GLOSSARY.md).

- Sapaan pemain memakai **“kamu”** (bukan “Anda”), sesuai glosarium proyek.
- Label UI ditulis huruf kecil di awal tanpa titik akhir; deskripsi dan surat
  memakai kalimat lengkap.
- Placeholder **tidak boleh diubah**: `{0}`, `{PAWN_nameDef}`, `[token]`, `\n`, dan
  markup seperti `(*Threat*)…(/Threat)` selalu dipertahankan persis.
- Nama key, defName, dan sisi kiri aturan grammar (`token->`) tidak diterjemahkan.
- Istilah teknis, nama diri, fragmen suku kata nama, dan aturan yang hanya berisi
  token dipertahankan apa adanya (misalnya *bandwidth*, *hemogen*, *deathrest*,
  *xenogerm*), karena padanannya memang sama dalam Bahasa Indonesia atau berfungsi
  sebagai nama.
- Terjemahan awal dibantu machine translation, kemudian dipoles manual. Validasi
  statis dijalankan dengan `tools/validate.py`; laporan terjemahan bawaan game
  dapat dijalankan sendiri di dalam game sesuai versi dan DLC yang aktif.

---

## 🤝 Kontribusi

1. Fork repo ini, lalu buat branch dari `main`.
2. Kerjakan perubahan di folder DLC yang sesuai (`Core/`, `Royalty/`, `Ideology/`,
   `Biotech/`, `Anomaly/`, `Odyssey/`).
3. Jaga placeholder tetap utuh, lalu jalankan `python3 tools/validate.py` sebelum commit.
4. Uji di dalam game, lalu generate *Translation report* — pastikan tidak ada error baru.
5. Kirim pull request dengan deskripsi singkat. PR kecil per kategori file lebih disukai.

```bash
git clone https://github.com/Alkirhmdni/Rimworld-indonesian-translation.git
cd Rimworld-indonesian-translation
python3 tools/validate.py
```

---

## 💛 Kredit dan pemilik game

| Peran | Nama |
|---|---|
| Pengembang & pemilik game | **Ludeon Studios** — <https://ludeon.com> |
| Desainer RimWorld | Tynan Sylvester |
| Penerjemah & pemelihara repo | **Alki Rahmadani** — <https://github.com/Alkirhmdni> |

Repo lokalisasi resmi Ludeon di GitHub: <https://github.com/Ludeon>  
Beli dan dukung pengembangnya di Steam: <https://store.steampowered.com/app/294100/RimWorld/>

> **Disclaimer:** proyek penggemar tidak resmi. Repo ini **tidak berafiliasi dengan,
> tidak didukung, dan tidak disetujui oleh Ludeon Studios**. *RimWorld* dan semua aset
> terkait adalah milik Ludeon Studios.
>
> “Portions of the materials used to create this content/mod are trademarks and/or
> copyrighted works of Ludeon Studios Inc. All rights reserved by Ludeon. This
> content/mod is not official and is not endorsed by Ludeon.”

---

## 📄 Lisensi

Teks terjemahan dalam repo ini dirilis di bawah **Lisensi MIT** (lihat
[`LICENSE`](LICENSE)), **tidak termasuk** RimWorld itu sendiri dan aset game
lainnya, yang tetap menjadi hak cipta Ludeon Studios.

---

## 🕘 Riwayat

| Tanggal | Perubahan |
|---|---|
| 14 Desember 2026 | Rilis awal terjemahan Bahasa Indonesia untuk Core, Royalty, Biotech, dan Odyssey |
| 14 Desember 2026 | Poles kualitas menyeluruh dan dukungan RimWorld 1.6/1.7 |
| 14 Desember 2026 | Konversi ke struktur folder per-DLC dan publikasi di GitHub |
| 14 Desember 2026 | Rilis v1.7.1: perbaikan istilah Odyssey dan dokumentasi cakupan |
| 14 Desember 2026 | Perbaikan hasil audit: backstory dan deskripsi Core terpotong, label BodyDef, istilah mekanoid/klaster/deathrest, key hilang, placeholder, newline literal, dan komentar sumber Inggris |
| 14 Desember 2026 | Rilis v1.7.2: paket dibangun ulang dari repo yang sudah diperbaiki, plus CI validasi |
| 15 Desember 2026 | Terjemahan Ideology selesai: seluruh Keyed dan DefInjected |
| 15 Desember 2026 | Terjemahan Anomaly selesai: seluruh Keyed dan DefInjected termasuk Strings nama creepjoiner; pembaruan statistik, dokumentasi, dan paket rilis |
| 15 Desember 2026 | Perbaikan hasil audit repo: pulihkan tag `(*Threat)`/`(/Threat)`, perbaiki kata ganti `Grammar.xml`, deduplikasi key `Keyed` saat build pack, perluas `validate.py`, sertakan `LICENSE`, serta sinkronisasi dokumentasi |

---

<details>
<summary>🛠️ Catatan maintainer</summary>

- **Social preview:** unggah `assets/social-preview.jpg` di
  *Settings → General → Social preview* agar tampilan repo lebih menarik saat dibagikan.
- **Validasi:** `python3 tools/validate.py`
- **Build paket:** `python3 tools/build_pack.py --zip`
- **Workflow CI:** `.github/workflows/validate.yml`

</details>
