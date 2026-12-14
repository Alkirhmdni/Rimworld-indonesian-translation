# RimWorld Bahasa Indonesia

![RimWorld](https://img.shields.io/badge/RimWorld-1.6_%2F_1.7-blue)
![Status terjemahan](https://img.shields.io/badge/Terjemahan-Core%20%C2%B7%20Royalty%20%C2%B7%20Biotech%20%C2%B7%20Odyssey-brightgreen)
![Translation report](https://img.shields.io/badge/Translation%20Report-0%20error-brightgreen)
![Bahasa Indonesia](https://img.shields.io/badge/Bahasa-Indonesia-redwhite)

Terjemahan Bahasa Indonesia lengkap untuk game inti **RimWorld (Core)** dan DLC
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

Terverifikasi pada **14 Desember 2026** di RimWorld 1.6/1.7 dengan DLC
Royalty, Biotech, dan Odyssey aktif, menggunakan **Generate translation report**
bawaan game:

| Pemeriksaan | Hasil |
|---|---|
| General load errors | 0 |
| Def-injected load errors | 0 |
| Missing keyed translations | 0 |
| Def-injected translations missing | 0 |
| Argument count mismatches | 0 |
| Unnecessary translations | 0 |

104 entri *“Keyed translations matching English”* adalah string yang memang identik
dalam Bahasa Indonesia (format seperti `{0} {1}`, singkatan, nama diri, dan kata serapan
seperti *normal*, *total*, *ultra*) — bukan kekurangan terjemahan.

### Progres per DLC dan Core

Angka entri adalah jumlah entri terjemahan yang ada di repo ini. Persentase dihitung
dari string teks yang benar-benar tampil di game (aturan token, fragmen nama, nama diri,
dan kata serapan yang sama ejaannya tidak dihitung sebagai kekurangan).

| Bagian | DefInjected | Keyed | Strings | Progres teks |
|---|---:|---:|---:|---|
| **Core** | 10.889 | 4.895 | 70 file | ✅ 100% |
| **Royalty** | 1.571 | 307 | — | ✅ 100% (2.606/2.606 string) |
| **Biotech** | 2.812 | 974 | 1 file | ✅ 100% (3.863/3.863 string) |
| **Odyssey** | 2.488 | 359 | — | ✅ 100% (4.217/4.217 string) |

String yang sengaja dipertahankan apa adanya (bukan kekurangan): Royalty 227 string,
Biotech 1.086 string, Odyssey 312 string — isinya aturan token, fragmen suku kata nama,
nama diri, istilah teknis/rekaan, dan kata serapan yang sama ejaannya.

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
├── LanguageInfo.xml
├── LangIcon.png
└── README.md
```

## Cara pemasangan

Ada dua cara memasang terjemahan ini: sebagai **mod** (paling mudah, disarankan)
atau **manual** per folder DLC. Keduanya menghasilkan terjemahan yang sama persis.

### A. Pasang sebagai mod (disarankan)

> Build mod ini **opsional**: cara pasang otomatis untuk kamu yang tidak ingin
> memasang terjemahan secara manual. Hasil terjemahannya sama persis dengan cara
> manual — pasang **salah satu saja**, jangan keduanya sekaligus.

1. Unduh `RimWorld-Indonesian-Language-Pack-v1.7.1.zip` dari halaman
   [**Releases**](../../releases) repo ini.
2. Ekstrak zip tersebut supaya kamu mendapatkan folder `RimWorld-Indonesian-Language-Pack/`.
3. Salin folder itu ke folder **Mods** RimWorld kamu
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
- Terjemahan awal dibantu machine translation, kemudian dipoles manual dan divalidasi
  dengan laporan terjemahan bawaan game hingga bersih total.

## Kontribusi

1. Fork repo ini, lalu buat branch dari `main`.
2. Kerjakan perubahan di folder DLC yang sesuai (`Core/`, `Royalty/`, `Biotech/`, `Odyssey/`).
3. Jaga placeholder tetap utuh dan pastikan XML valid.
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
| 14 Desember 2026 | Verifikasi TranslationReport bersih total (0 error, 0 missing) dan poles kualitas menyeluruh, termasuk dukungan RimWorld 1.6/1.7 |
| 14 Desember 2026 | Konversi ke struktur folder per-DLC dan publikasi di GitHub |
| 14 Desember 2026 | Rilis v1.7.1: perbaikan istilah Odyssey dan dokumentasi cakupan |
