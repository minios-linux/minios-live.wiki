<a id="using-rufus-windows"></a>
# Menggunakan Rufus (Windows)

Rufus adalah utilitas populer untuk Windows yang membantu memformat dan membuat USB drive bootable.

<a id="important"></a>
## Penting

⚠️ **Peringatan:** Pemilihan perangkat yang salah akan menyebabkan kehilangan data! Selalu periksa kembali drive yang dipilih dan lakukan backup data penting.

<a id="drive-requirements"></a>
## Persyaratan Drive

<a id="drive-size"></a>
### Ukuran Drive

Lihat [Panduan Kompatibilitas Hardware](Hardware-Compatibility-id#system-requirements) untuk persyaratan sistem dan ukuran drive secara detail.

<a id="installing-rufus"></a>
## Instalasi Rufus

1. **Unduh Rufus** dari [situs resmi](https://rufus.ie/)
2. **Jalankan programnya** - Rufus tidak memerlukan instalasi, ini adalah aplikasi portabel

<a id="creating-bootable-usb-drive"></a>
## Membuat USB Drive Bootable

Rufus menawarkan dua metode untuk menulis MiniOS ke USB drive:

<a id="method-1-dd-mode-recommended"></a>
### Metode 1: DD Mode (Direkomendasikan)

1. **Jalankan Rufus** sebagai administrator
2. **Pilih USB drive** pada kolom "Device"
3. **Pilih file ISO MiniOS**:
   - Klik tombol "SELECT"
   - Cari dan pilih file ISO MiniOS yang sudah diunduh
4. **Pilih mode penulisan**:
   - Pada dialog "Hybrid ISO image detected", pilih **"Write in DD Image mode"**
5. **Mulai proses**: Klik tombol "START"
6. **Konfirmasi tindakan** - semua data di drive akan dihapus
7. **Tunggu hingga proses penulisan selesai**

<a id="method-2-iso-mode-alternative"></a>
### Metode 2: ISO Mode (Alternatif)

1. **Jalankan Rufus** sebagai administrator
2. **Pilih USB drive** pada kolom "Device"
3. **Pilih file ISO MiniOS**:
   - Klik tombol "SELECT"
   - Cari dan pilih file ISO MiniOS yang sudah diunduh
4. **Pilih mode penulisan**:
   - Pada dialog "Hybrid ISO image detected", pilih **"Write in ISO Image mode"**
5. **Konfigurasi pengaturan**:
   - **File system**: FAT32 (disarankan) atau NTFS
   - ⚠️ **Jika memilih NTFS**: Booting mode EFI mungkin tidak tersedia
6. **Mulai proses**: Klik tombol "START"
7. **Konfirmasi format** - semua data di drive akan dihapus

<a id="automatic-change-persistence"></a>
## Persistensi Perubahan Otomatis

MiniOS akan otomatis mendeteksi metode penulisan dan mengatur persistensi perubahan:

- **DD mode**: Jika ada ruang kosong, akan membuat partisi ext4 untuk performa maksimal
- **ISO mode**: Menggunakan file dinamis untuk menyimpan perubahan

<a id="parameter-configuration-for-advanced-users"></a>
### Konfigurasi Parameter (untuk Pengguna Lanjutan)

Jika diperlukan konfigurasi persistensi yang lebih spesifik, parameter boot dapat digunakan:

- `perchmode=native` - Menyimpan langsung ke partisi (untuk DD mode)
- `perchmode=dynfilefs` - File yang dapat diperluas secara dinamis
- `perchmode=raw` - File dengan ukuran tetap
- `perchsize=8000` - Ukuran ruang penyimpanan data dalam MB

Detail ada di [parameter boot](Boot-Parameters-id).
