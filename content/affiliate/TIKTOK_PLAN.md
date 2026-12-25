# Pelan Video Affiliate TikTok + FB Reels (mula 29 Dis 2026)

## Ringkasan
- **3 video affiliate seminggu**: Selasa, Khamis, Sabtu, pukul 20:00.
  - Video isu semasa harian kekal pada 11:00 (TikTok) dan 21:00 (FB).
- **TikTok**: produk dalam bakul kuning (TikTok Shop).
- **FB Reels**: banner produk Shopee (Creator Dashboard → Affiliate partnerships: "You're eligible").
- **Gaya video sama** seperti video sekarang (penerangan berfakta). Produk ialah *satu contoh* yang lepas senarai semak, bukan iklan keras.

## Pembahagian kerja
| Langkah | Siapa |
|---|---|
| Pilih produk dari TikTok Shop dan hantar nama + link TikTok + link Shopee | Pemilik |
| Semak fakta produk (2+ sumber), tambah dalam products.csv | Claude |
| Tulis skrip video + caption TikTok + caption FB (Ahad, untuk 3 video minggu itu) | Claude |
| Buat video dan upload ke folder Drive affiliate | Pemilik |
| Post TikTok dari app + tambah produk ke bakul kuning | Pemilik (lihat nota API) |
| Post FB Reel dari app + tambah banner Shopee | Pemilik |
| Semakan mingguan (views, klik bakul, order, komisen) | Claude, dari screenshot dashboard pemilik |

**Nota API:** produk bakul kuning TikTok dan banner Shopee FB ditambah dalam app semasa post. Setakat yang saya tahu, Zernio dan Meta Graph API tidak boleh melekatkan produk. Jadi video affiliate dipost manual. Ini belum disahkan dengan dokumentasi Zernio.

**Folder Drive:** video affiliate mesti diletak dalam subfolder berasingan supaya task video harian tidak post video itu secara automatik. Task harian memang abaikan subfolder.

## Format video (30–60 saat)
1. **Hook (3 saat pertama):** tabiat biasa + kejutan. Contoh: "ramai ukur tekanan darah guna cuff yang salah saiz."
2. **Fakta:** nama badan sebenar (KKM, WHO, CDC, BHF, NHS).
3. **Senarai semak beli:** 2–3 perkara yang perlu ada pada produk jenis ini.
4. **Contoh produk:** "yang ni lepas senarai semak tu" + satu kelemahan jujur (honest_caveat).
5. **Penutup:** satu sentuhan Islamik/syukur.

**Caption:** fakta ringkas + "(affiliate, produk dalam bakul kuning)" sebagai pendedahan.
- Tiada ajakan komen/like/share/follow/save.
- "RM" huruf besar.

**Peraturan produk kesihatan:**
- Jangan dakwa menyembuh atau merawat.
- Suplemen mesti ada nombor MAL dan halal.
- Alat perubatan: sebut "bukan ganti doktor".

## Jadual 2 minggu pertama
| Tarikh | Produk | Angle | Status fakta |
|---|---|---|---|
| Sel 29 Dis | Omron HEM-7183T1-C | Cuff salah saiz = bacaan lari (BHF, Which?) | ✅ sudah disahkan |
| Kha 31 Dis | Autan | Cuti sekolah: cara sapu losyen nyamuk pada anak (CDC, EPA) | ✅ sudah disahkan |
| Sab 2 Jan | usmile Optical White | Ubat gigi "putih segera" ialah color corrector, bukan pemutih | ✅ sudah disahkan |
| Sel 5 Jan | **Produk baru: barang sekolah** (kasut/beg) | Cara bahagi BAP RM200 (sejajar video 54 pada 7 Jan) | ⏳ perlu produk |
| Kha 7 Jan | **Produk baru: panas El Nino** (kipas mudah alih / botol air) | Tanda strok haba KKM + cara elak (sejajar video 52 pada 6 Jan) | ⏳ perlu produk |
| Sab 9 Jan | Vitamin D (VitaHealth) | Siapa yang paling berisiko kurang vitamin D | ✅ sudah disahkan |

## Kalendar musim (cari produk awal)
- **Jan:** sekolah dibuka (BAP mula 10/11 Jan); cuaca panas El Nino (hujung Jan–Mac).
- **Hujung Jan–Feb:** persiapan Ramadan. Ramadan 1448H dijangka bermula sekitar 8 Feb 2027 (sahkan nanti).
  - Produk yang sesuai: kurma, telekung, alat dapur untuk sahur/iftar (air fryer sesuai di sini).
- **Mac:** persiapan Raya (Aidilfitri dijangka sekitar 9–10 Mac 2027, sahkan nanti), duit raya, baju.

## Cara pilih produk baru
- **Kedai:** official store atau Mall.
- **Prestasi:** rating 4.7+, ribuan terjual.
- **Kesesuaian:** sesuai dengan niche Cik Alya (duit, keluarga, kesihatan, rumah).
- **Komisen:** keutamaan kepada komisen 8%+, atau produk ada free sample.
- **Elak:** produk kurus/diet "ajaib", produk tanpa MAL/halal, dan produk yang dakwaannya tak boleh disahkan.

## Ukuran kejayaan (semak selepas 4 minggu = 12 video)
| Ukuran | Sasaran awal |
|---|---|
| Views median video affiliate | ≥ 50% daripada median video isu semasa |
| Klik bakul / views | ≥ 1% |
| Order sebulan | Rekod dulu, tetapkan sasaran selepas minggu 4 |

- Format atau kategori dengan 0 order selepas 3 video: tukar.
- Jika follower mula turun atau komen "akaun jual barang", kurangkan kepada 2 seminggu.
