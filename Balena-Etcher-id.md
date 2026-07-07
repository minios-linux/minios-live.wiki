<a id="using-balena-etcher"></a>
# Menggunakan Balena Etcher

Balena Etcher adalah program lintas platform yang praktis untuk menulis image ISO ke USB drive. Cocok untuk Windows, macOS, dan Linux.

<a id="important"></a>
## Penting

⚠️ **Peringatan:** Pemilihan perangkat yang salah dapat menyebabkan kehilangan data! Selalu periksa kembali drive yang dipilih dan lakukan backup data penting.

<a id="drive-requirements"></a>
## Persyaratan Drive

<a id="drive-size"></a>
### Ukuran Drive

Lihat [Panduan Kompatibilitas Perangkat Keras](Hardware-Compatibility-id#system-requirements) untuk persyaratan sistem dan ukuran drive secara detail.

<a id="preparation"></a>
## Persiapan

1. Unduh Balena Etcher dari [situs resmi](https://www.balena.io/etcher/)
2. Instal program di OS Anda
3. Hubungkan USB drive

<a id="creating-bootable-usb-drive"></a>
## Membuat USB Drive Bootable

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

<a id="automatic-change-persistence"></a>
## Persistensi Perubahan Otomatis

Pada boot pertama, MiniOS akan memeriksa tipe sistem file drive dan memilih mode persistensi perubahan yang optimal. Jika ada ruang kosong, sistem akan otomatis membuat partisi ext4 untuk performa maksimal.

<a id="parameter-configuration-for-advanced-users"></a>
### Konfigurasi Parameter (untuk Pengguna Lanjutan)

Jika diperlukan konfigurasi persistensi yang lebih spesifik, parameter boot dapat digunakan:

- `perchmode=native` - Menyimpan langsung ke partisi (default, tercepat)
- `perchmode=dynfilefs` - File yang dapat diperluas secara dinamis
- `perchmode=raw` - File dengan ukuran tetap
- `perchsize=8000` - Ukuran ruang penyimpanan data dalam MB untuk file image

Detail ada di [parameter boot](Boot-Parameters-id).
