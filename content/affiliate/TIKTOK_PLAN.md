# Pelan Video Affiliate TikTok + FB Reels (mula 29 Dis 2026; baju perempuan mulai 5 Jan 2027)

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

## FOKUS: BAJU PEREMPUAN (pemilik putuskan 25 Dis 2026)
- **Mulai 5 Jan 2027**, video affiliate TikTok/FB HANYA untuk pakaian perempuan:
  - baju kurung / Raya
  - blouse / casual muslimah
  - tudung / shawl
  - jubah / abaya / dress
- **Harga:** campuran, iaitu tudung/blouse bawah RM50 dan set Raya/jubah RM50–RM150.
- **Visual:** gambar/klip dari listing TikTok Shop dalam gaya video sekarang.
  - Jika boleh, minta *free sample* supaya dapat rakam close-up kain (tangan sahaja, tanpa muka). Ini lebih meyakinkan.
- **Video kesihatan:** 3 video yang sudah ditulis (Omron 29 Dis, Autan 31 Dis, usmile 2 Jan) kekal untuk minggu ini sahaja.
- **Threads:** affiliate Threads (task harian) TIDAK berubah, masih produk kesihatan/rumah.

### Jadual
| Tarikh | Produk | Angle | Status |
|---|---|---|---|
| Sel 29 Dis | Omron | Cuff salah saiz = bacaan lari | ✅ skrip AFF01 |
| Kha 31 Dis | Autan | Jangan sapu losyen nyamuk pada tangan anak | ✅ skrip AFF02 |
| Sab 2 Jan | usmile | "Putih segera" = color corrector | ✅ skrip AFF03 |
| Sel 5 Jan | Blouse / casual muslimah | Cara ukur badan dan baca size chart sebelum beli online | ⏳ perlu produk |
| Kha 7 Jan | Blouse atau jubah kain ringan | Cuaca panas El Nino: pilih kain yang lebih selesa (fakta kain disahkan dulu) | ⏳ perlu produk |
| Sab 9 Jan | Tudung / shawl | Cara baca listing: bahan, gambar pembeli sebenar, rating, size | ⏳ perlu produk |

### Kalendar musim pakaian
- **Jan:** blouse dan tudung untuk kerja/sekolah; kain ringan untuk cuaca panas.
- **Hujung Jan–awal Feb:** jubah/abaya/telekung untuk Ramadan (dijangka bermula sekitar 8 Feb 2027, sahkan nanti).
- **Feb–awal Mac:** PUNCAK baju kurung Raya (Aidilfitri dijangka sekitar 9–10 Mac 2027, sahkan nanti).
  - Mula promosi set Raya seawal pertengahan Januari, sebelum orang sibuk beli.

### Bank angle (berfakta, sesuai gaya Cik Alya)
1. Cara ukur dada/pinggang/pinggul dan banding dengan size chart.
2. Jenis kain dan keselesaan dalam cuaca panas (sahkan fakta dulu).
3. Beza kain baju kurung yang biasa dijual (cotton, crepe, satin), semua fakta disahkan dulu.
4. Cara jaga baju supaya warna tak cepat pudar: ikut label penjagaan.
5. Cara baca listing: bahan dinyatakan, gambar pembeli sebenar, rating, berapa terjual.
6. Ciri pakaian menutup aurat. Topik agama: hanya petik panduan rasmi (contoh JAKIM) yang disahkan.
7. Beli baju Raya awal: elak saiz habis dan penghantaran lambat (tiada angka direka).

### Cara pilih produk pakaian
- **Kedai:** kedai dengan rating 4.7+ dan ribuan terjual.
- **Ulasan:** ada gambar pembeli sebenar dalam ulasan.
- **Listing lengkap:** bahan kain dan size chart dinyatakan dengan jelas.
- **Komisen:** keutamaan kepada komisen 10%+ atau produk ada free sample.
- **Kelemahan jujur:** catat satu kelemahan sebenar dari ulasan (contoh "kain agak nipis, perlu inner").

## Ukuran kejayaan (semak selepas 4 minggu = 12 video)
| Ukuran | Sasaran awal |
|---|---|
| Views median video affiliate | ≥ 50% daripada median video isu semasa |
| Klik bakul / views | ≥ 1% |
| Order sebulan | Rekod dulu, tetapkan sasaran selepas minggu 4 |

- Format atau kategori dengan 0 order selepas 3 video: tukar.
- Jika follower mula turun atau komen "akaun jual barang", kurangkan kepada 2 seminggu.

## Produk pakaian (video sahaja; JANGAN masukkan dalam products.csv supaya task Threads tak guna)
| ID video | Produk | TikTok | Shopee | Nota |
|---|---|---|---|---|
| AFF04 | Kurung Pahang (4 corak: cream floral, black star, pastel watercolour, botanical) | https://vt.tiktok.com/ZS9m19gYBrf7W-Be7wR/ | https://s.shopee.com.my/1qeeagIWH7 | Poster penjual: "Soft Cotton, Berpesak, Kain Susun Tepi" (semak listing sebelum guna dalam caption). Prompt: prompts/KURUNG_PAHANG_OMNI.md |

Video siap diletak dalam Drive folder "Affiliate (jangan auto post)" (id 1GBOB23UGCpalNYo_0o7O5esUz9DlgAS7), nama fail: AFF04_KURUNG_PAHANG.mp4 (klip mentah: AFF04_clip_A1.mp4 dan seterusnya).
- 26 Dis 2026 (pemilik minta): versi teks Kurung Pahang juga di Threads (T037, 22:00, Zernio 6b2e8a1550eeb942a1a306f9) dan FB Page post teks (20:00, id 1633037906554248_122109073365585087). product_id T037 sengaja kosong supaya task affiliate Threads tak pilih produk pakaian.
