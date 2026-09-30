<a id="balena-etcher"></a>
# Balena Etcher

Balena Etcher adalah program lintas platform yang praktis untuk menulis image ISO ke USB drive. Cocok untuk Windows, macOS, dan Linux.

<a id="important"></a>
## Penting

**Peringatan:** Pemilihan perangkat yang salah akan menyebabkan kehilangan data! Selalu periksa kembali drive yang dipilih dan lakukan backup data penting.

<a id="drive-requirements"></a>
## Persyaratan Drive

<a id="drive-size"></a>
### Ukuran Drive

Lihat [Panduan Kompatibilitas Hardware](Hardware-Compatibility-id) untuk persyaratan sistem dan ukuran drive secara detail.

<a id="preparation"></a>
## Persiapan

1. Unduh Balena Etcher dari [situs resmi](https://www.balena.io/etcher/)
2. Instal program pada sistem operasi Anda
3. Hubungkan USB drive

<a id="creating-bootable-usb-drive"></a>
## Membuat USB Bootable

1. Jalankan Balena Etcher
2. Pilih image ISO MiniOS:
   - Klik "Flash from file"
   - Tentukan lokasi file ISO
3. Pilih USB drive tujuan:
   - Klik "Select target"
   - Periksa model dan ukuran perangkat
4. Mulai proses penulisan:
   - Klik "Flash!"
   - Tunggu hingga proses selesai (5–15 menit)

<a id="result-and-persistence"></a>
## Hasil dan persistensi

Etcher melakukan penulisan image secara mentah: ia menyalin tata letak ISO ke seluruh perangkat target. Etcher tidak membuat partisi ext4 di ruang yang tidak terpakai, tidak membuat sesi persistensi, maupun melakukan deployment Penginstal MiniOS.

Persistensi hanya diaktifkan jika ada entri boot atau baris perintah kernel yang memintanya, dan tetap membutuhkan media penyimpanan yang dapat ditulis dengan benar. Lihat [Mode Boot](Boot-Modes-id) dan [Persistensi Initrd](Persistence-Internals-id) sebelum mengandalkan perubahan yang disimpan.
