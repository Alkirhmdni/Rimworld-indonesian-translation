# RimWorld Bahasa Indonesia

![RimWorld](https://img.shields.io/badge/RimWorld-1.6_%2F_1.7-blue)
![Status terjemahan](https://img.shields.io/badge/Terjemahan-Core%20%C2%B7%20Royalty%20%C2%B7%20Biotech%20%C2%B7%20Odyssey-brightgreen)
![Validasi statis](https://img.shields.io/badge/Validasi%20statis-XML%20valid-brightgreen)
![Bahasa Indonesia](https://img.shields.io/badge/Bahasa-Indonesia-redwhite)

Terjemahan Bahasa Indonesia untuk game inti **RimWorld (Core)** dan DLC
**Royalty**, **Biotech**, serta **Odyssey**, disusun dalam struktur folder per-DLC
mengikuti format repo lokalisasi resmi Ludeon.

---

## Daftar isi

- [Tentang](#tentang)
- [Status dan verifikasi](#status-dan-verifikasi)
- [Cakupan terjemahan](#cakupan-terjemahan)
- [Struktur repo](#struktur-repo)
- [Cara pemasangan](#cara-pemasangan)
- [Catatan terjemahan](#catatan-terjemahan)
- [Kontribusi](#kontribusi)
- [Kredit dan pemilik game](#kredit-dan-pemilik-game)
- [Lisensi](#lisensi)
- [Riwayat](#riwayat)

## Tentang

Proyek ini menerjemahkan seluruh teks RimWorld ke Bahasa Indonesia: label dan deskripsi
item, bangunan, trait, dan event; teks antarmuka; backstory pawn; quest dan surat;
deskripsi seni/kisah (tale); serta daftar kata pembentuk nama.

Halaman resmi permainan: <https://rimworldgame.com>

## Status dan verifikasi

Repo ini diverifikasi secara **statis** pada **14 Desember 2026**:

| Pemeriksaan statis | Hasil |
|---|---|
| File XML dapat di-parse | 727 / 727 |
| Key duplikat dalam satu file | 0 |
| Newline/tab literal di nilai | 0 |
| Kurung kurawal `{ }` dan token `[ ]` tidak valid | 0 |
| Komentar `<!-- EN: ... -->` bermasalah | 0 |

Jalankan sendiri dengan:

```bash
python3 tools/validate.py
```

Workflow CI ada di `.github/workflows/validate.yml` dan berjalan otomatis
pada setiap push ke `main` serta pull request. Template yang sama tersedia
di `tools/validate.workflow.yml.example`.

Laporan **Generate translation report** bawaan game tidak diklaim di sini karena
hasilnya bergantung pada versi game, DLC yang aktif, dan mod lain. Jalankan di
dalam game untuk memeriksa hasil akhir.

### String yang identik dengan bahasa Inggris

Sebagian entri memang sama dengan bahasa Inggris dan bukan kekurangan terjemahan:
format seperti `{0} {1}`, singkatan, nama diri, nama model mekanoid, dan kata serapan
seperti *normal*, *total*, *ultra*. Jumlahnya dapat dihitung ulang dari repo:
**104 entri Keyed** dan **254 entri DefInjected**. Sisanya sebagian besar nama diri,
nama model mekanoid, istilah rekaan, nama ilmiah, dan kata serapan yang memang sama
ejaannya.

### Progres per DLC dan Core

Angka di bawah adalah jumlah entri terjemahan yang ada di repo ini, bukan klaim
bahwa semua varian opsional sudah diterjemahkan.

| Bagian | File XML | DefInjected | Keyed | Strings |
|---|---:|---:|---:|---:|
| **Core** | 181 | 10.889 | 4.897 | 70 file |
| **Royalty** | 146 | 1.571 | 307 | — |
| **Biotech** | 206 | 2.806 | 975 | 1 file |
| **Odyssey** | 193 | 2.488 | 360 | — |

Varian opsional yang belum semuanya diterjemahkan antara lain `titleFemale` /
`titleShortFemale` pada backstory, label `Blueprint_` / `Frame_` / `Corpse_` implisit,
resep `Administer_*` / `Make_Apparel_*` implisit, serta `labelPlural` dan life stage
hewan. Game akan memakai fallback untuk entri yang tidak ada.

### DLC yang belum dikerjakan

| DLC | Status | Keterangan |
|---|---|---|
| **Ideology** | ❌ Belum dikerjakan | Tidak ada folder `Ideology/` di repo ini; teksnya tampil Bahasa Inggris bila DLC ini aktif |
| **Anomaly** | ❌ Belum dikerjakan | Tidak ada folder `Anomaly/` di repo ini; termasuk entri ber-MayRequire Anomaly yang sengaja tidak disertakan di build repo ini |

## Cakupan terjemahan

- **DefInjected** — label, deskripsi, dan field teks pada semua def (ThingDef, TraitDef,
  HediffDef, ResearchProjectDef, QuestScriptDef, TaleDef, SkillDef, PawnKindDef, dll.)
- **Keyed** — string antarmuka, menu, opsi, pesan, dan surat dari kode game
- **Strings** — daftar kata untuk generator nama pawn/faksi/kota, deskripsi seni, dan teks prosedural
- File bahasa disertai `LanguageInfo.xml` dan `LangIcon.png` dengan kredit penerjemah

## Struktur repo

```
.
├── Core/            # DefInjected/  Keyed/  Strings/
├── Royalty/         # DefInjected/  Keyed/
├── Biotech/         # DefInjected/  Keyed/  Strings/
├── Odyssey/         # DefInjected/  Keyed/
├── About/           # About.xml  Preview.png (metadata mod)
├── tools/           # validate.py  build_pack.py  validate.workflow.yml.example
├── .github/         # workflow validasi
├── LanguageInfo.xml
├── LangIcon.png
├── README-ID.txt
└── README.md
```

## Cara pemasangan

Ada dua cara memasang terjemahan ini: sebagai **mod** (paling mudah, disarankan)
atau **manual** per folder DLC. Keduanya menghasilkan terjemahan yang sama persis.

### A. Pasang sebagai mod (disarankan)

> Build mod ini **opsional**: cara pasang otomatis untuk kamu yang tidak ingin
> memasang terjemahan secara manual. Hasil terjemahannya sama persis dengan cara
> manual — pasang **salah satu saja**, jangan keduanya sekaligus.

1. Unduh `RimWorld-Indonesian-Language-Pack.zip` dari halaman
   [**Releases**](../../releases) repo ini, atau bangun sendiri dari repo:
   ```bash
   python3 tools/build_pack.py --zip
   ```
   Hasilnya ada di `build/RimWorld-Indonesian-Language-Pack.zip`.
2. Ekstrak zip tersebut supaya kamu mendapatkan folder `RimWorld-Indonesian-Language-Pack/`.
3. Salin folder itu ke folder **Mods** RimWorld kamu.
4. Buka game → **Mods** → aktifkan **RimWorld Indonesian Language Pack**, lalu tutup dan restart game.
5. Pilih **Bahasa Indonesia** di *Options > Language*.

Pack mod ini berisi gabungan Core, Royalty, Biotech, dan Odyssey dalam satu paket,
dengan `supportedVersions` untuk RimWorld 1.6 dan 1.7.

### B. Pasang manual per folder DLC

Salin setiap folder DLC ke folder bahasa Indonesia pada instalasi game kamu, misalnya:

```
<folder game>/Data/Core/Languages/Indonesian/       ← isi folder Core/ di repo ini
<folder game>/Data/Royalty/Languages/Indonesian/    ← isi folder Royalty/ di repo ini
<folder game>/Data/Biotech/Languages/Indonesian/    ← isi folder Biotech/ di repo ini
<folder game>/Data/Odyssey/Languages/Indonesian/    ← isi folder Odyssey/ di repo ini
```

lalu salin `LanguageInfo.xml` dan `LangIcon.png` ke
`<folder game>/Data/Core/Languages/Indonesian/`.

Aktifkan DLC yang kamu miliki, pilih **Bahasa Indonesia** di *Options > Language*,
lalu restart game.

## Catatan terjemahan

Glosarium lengkap (Core, Royalty, Biotech, Odyssey), aturan gaya bahasa, dan
placeholder ada di [**GLOSSARY.md**](GLOSSARY.md).

- Sapaan pemain memakai **“kamu”** (bukan “Anda”), sesuai glosarium proyek.
- Label UI ditulis huruf kecil di awal tanpa titik akhir; deskripsi dan surat memakai kalimat lengkap.
- Placeholder **tidak boleh diubah**: `{0}`, `{PAWN_nameDef}`, `[token]`, `\n`, dan markup
  seperti `(*Threat*)…(/Threat)` selalu dipertahankan persis.
- Nama key, defName, dan sisi kiri aturan grammar (`token->`) tidak diterjemahkan.
- Istilah teknis, nama diri, fragmen suku kata nama, dan aturan yang hanya berisi token
  dipertahankan apa adanya (misalnya *bandwidth*, *hemogen*, *deathrest*, *xenogerm*),
  karena padanannya memang sama dalam Bahasa Indonesia atau berfungsi sebagai nama.
- Terjemahan awal dibantu machine translation, kemudian dipoles manual. Validasi
  statis dijalankan dengan `tools/validate.py`; laporan terjemahan bawaan game
  dapat dijalankan sendiri di dalam game sesuai versi dan DLC yang aktif.

## Kontribusi

1. Fork repo ini, lalu buat branch dari `main`.
2. Kerjakan perubahan di folder DLC yang sesuai (`Core/`, `Royalty/`, `Biotech/`, `Odyssey/`).
3. Jaga placeholder tetap utuh, lalu jalankan `python3 tools/validate.py` sebelum commit.
4. Uji di dalam game, lalu generate *Translation report* — pastikan tidak ada error baru.
5. Kirim pull request dengan deskripsi singkat perubahannya. PR kecil per kategori file lebih disukai.

## Kredit dan pemilik game

| Peran | Nama |
|---|---|
| Pengembang & pemilik game | **Ludeon Studios** — <https://ludeon.com> |
| Desainer RimWorld | Tynan Sylvester |
| Penerjemah & pemelihara repo | **Alkirhmdni** — <https://github.com/Alkirhmdni> |

Repo lokalisasi resmi Ludeon di GitHub: <https://github.com/Ludeon>  
Beli dan dukung pengembangnya di Steam: <https://store.steampowered.com/app/294100/RimWorld/>

> **Disclaimer:** proyek penggemar tidak resmi. Repo ini **tidak berafiliasi dengan,
> tidak didukung, dan tidak disetujui oleh Ludeon Studios**. *RimWorld* dan semua aset
> terkait adalah milik Ludeon Studios.
>
> “Portions of the materials used to create this content/mod are trademarks and/or
> copyrighted works of Ludeon Studios Inc. All rights reserved by Ludeon. This
> content/mod is not official and is not endorsed by Ludeon.”

## Lisensi

Teks terjemahan dalam repo ini dirilis di bawah Lisensi MIT (lihat [`LICENSE`](LICENSE)),
**tidak termasuk** RimWorld itu sendiri dan aset game lainnya, yang tetap menjadi hak
cipta Ludeon Studios.

## Riwayat

| Tanggal | Perubahan |
|---|---|
| 14 Desember 2026 | Rilis awal terjemahan Bahasa Indonesia untuk Core, Royalty, Biotech, dan Odyssey |
| 14 Desember 2026 | Poles kualitas menyeluruh dan dukungan RimWorld 1.6/1.7 |
| 14 Desember 2026 | Konversi ke struktur folder per-DLC dan publikasi di GitHub |
| 14 Desember 2026 | Rilis v1.7.1: perbaikan istilah Odyssey dan dokumentasi cakupan |
| 14 Desember 2026 | Perbaikan hasil audit: 11 backstory dan 10 deskripsi Core terpotong, 70 label BodyDef, istilah mekanoid/klaster/deathrest, 4 key hilang, token placeholder, newline literal, komentar sumber Inggris, serta validasi statis dan build script |
| 14 Desember 2026 | Rilis v1.7.2: paket dibangun ulang dari repo yang sudah diperbaiki, plus CI validasi |
