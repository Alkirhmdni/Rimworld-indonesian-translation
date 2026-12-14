# RimWorld Bahasa Indonesia

Terjemahan Bahasa Indonesia untuk RimWorld 1.6/1.7 (RimDroid) — Core, Royalty, Biotech, dan Odyssey.

**Status:** laporan terjemahan dari game bersih total (0 load error, 0 keyed hilang,
0 def-injected hilang) untuk Core + Royalty + Biotech + Odyssey, terverifikasi 14 Desember 2026.

## Struktur folder

Mengikuti struktur repo resmi Ludeon, dipisah per DLC:

```
Core/        DefInjected/ Keyed/ Strings/
Royalty/     DefInjected/ Keyed/
Biotech/     DefInjected/ Keyed/ Strings/
Odyssey/     DefInjected/ Keyed/
Ideology/    DefInjected/        (baru berisi entri AncientBridge; terjemahan Ideology belum termasuk)
LanguageInfo.xml
LangIcon.png
```

Folder **Anomaly** belum termasuk (entri ber-MayRequire Anomaly sengaja tidak disertakan
di build ini; teksnya tetap tersedia di proyek Odyssey terpisah).

String yang dipertahankan apa adanya adalah aturan token, fragmen suku kata nama,
nama diri, istilah teknis/rekaan, dan kata serapan yang sama ejaannya dalam Bahasa Indonesia.
Sapaan memakai “kamu” sesuai glosarium proyek.

## Cara pakai

Salin setiap folder DLC ke folder bahasa game, misalnya:

- `Core/` → `<folder game>/Data/Core/Languages/Indonesian/`
- `Royalty/` → `<folder game>/Data/Royalty/Languages/Indonesian/`
- `Biotech/` → `<folder game>/Data/Biotech/Languages/Indonesian/`
- `Odyssey/` → `<folder game>/Data/Odyssey/Languages/Indonesian/`

lalu salin `LanguageInfo.xml` dan `LangIcon.png` ke `<folder game>/Data/Core/Languages/Indonesian/`,
pilih **Bahasa Indonesia** di Options > Language, dan restart game.
Di RimDroid/Android, sesuaikan dengan folder instalasi RimDroid di perangkatmu.

Alternatif: seluruh isi repo ini juga bisa dikemas sebagai satu mod language-pack
dengan folder `Languages/Indonesian/` berisi gabungan semua folder DLC di atas.
