<a id="balena-etcher"></a>
# Balena Etcher

Balena Etcher adalah program lintas platform yang praktis untuk menulis image ISO ke drive USB. Cocok untuk Windows, macOS, dan Linux.

<a id="important"></a>
## Penting

**Peringatan:** Salah memilih perangkat dapat menyebabkan kehilangan data! Selalu periksa kembali drive yang dipilih dan cadangkan data penting.

<a id="drive-requirements"></a>
## Persyaratan Drive

<a id="drive-size"></a>
### Ukuran Drive

Lihat [Panduan Kompatibilitas Perangkat Keras](Hardware-Compatibility-id) untuk mengetahui persyaratan sistem dan ukuran drive secara terperinci.

<a id="preparation"></a>
## Persiapan

1. Unduh Balena Etcher dari [situs web resmi](https://www.balena.io/etcher/)
2. Instal program di OS Anda
3. Sambungkan drive USB

<a id="creating-bootable-usb-drive"></a>
## Membuat Drive USB Bootable

1. Jalankan Balena Etcher
2. Pilih image ISO MiniOS:
   - Klik "Flash from file"
   - Tentukan lokasi file ISO
3. Pilih drive USB tujuan:
   - Klik "Select target"
   - Periksa model dan kapasitas perangkat
4. Mulai menulis:
   - Klik "Flash!"
   - Tunggu hingga proses selesai (5–15 menit)

<a id="result-and-persistence"></a>
## Hasil dan persistensi

Etcher menulis image mentah: tata letak ISO disalin ke seluruh perangkat tujuan. Etcher tidak membuat partisi ext4 di ruang yang tidak terpakai, membuat sesi persistensi, atau melakukan deployment Penginstal MiniOS.

Persistensi hanya diaktifkan jika entri boot atau baris perintah kernel memintanya, dan tetap memerlukan media penyimpanan yang dapat ditulisi. Lihat [Mode boot](Boot-Modes-id) dan [Persistensi Initrd](Persistence-Internals-id) sebelum mengandalkan perubahan yang tersimpan.
