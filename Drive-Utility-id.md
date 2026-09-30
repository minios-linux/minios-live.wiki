<a id="drive-utility"></a>
# Utilitas Disk

Utilitas Disk adalah alat grafis untuk menulis citra ISO MiniOS ke drive USB.

**Instalasi:** Tersedia secara default di MiniOS, untuk distribusi lain lihat https://github.com/minios-linux/driveutility

<a id="important"></a>
## Penting

**Peringatan:** Pemilihan perangkat yang salah akan menyebabkan kehilangan data! Selalu periksa kembali drive yang dipilih dan lakukan backup data penting.

<a id="drive-requirements"></a>
## Persyaratan Drive

<a id="drive-size-for-minios-writing"></a>
### Ukuran Drive (untuk penulisan MiniOS)

Lihat [Panduan Kompatibilitas Perangkat Keras](Hardware-Compatibility-id) untuk persyaratan sistem dan ukuran drive secara detail.

<a id="supported-filesystems"></a>
### Filesystem yang Didukung

- **FAT32**: kompatibilitas maksimal
- **NTFS**: kompatibel dengan Windows
- **EXT4**: direkomendasikan untuk Linux

<a id="launching-drive-utility"></a>
## Meluncurkan Utilitas Disk

**Melalui menu aplikasi:**
1. Buka menu → Sistem → "Utilitas Disk"

**Melalui terminal:**
```bash
driveutility
```

<a id="creating-bootable-usb-drive"></a>
## Membuat USB Drive Bootable

1. **Pilih mode "Write"** di jendela utama program
2. **Pilih file ISO MiniOS:**
   - Klik tombol "Browse" di sebelah kolom "Source"
   - Temukan dan pilih file MiniOS.iso yang sudah diunduh
3. **Pilih drive tujuan:**
   - Pilih USB drive Anda dari daftar perangkat
   - Pastikan pilihan berdasarkan ukuran dan model
4. **Mulai penulisan:**
   - Klik tombol "Write"
   - Konfirmasi operasi - semua data di drive akan dihapus
5. **Tunggu hingga selesai** - proses ini akan memakan waktu beberapa menit

<a id="result-and-persistence"></a>
## Hasil dan persistensi

Mode tulis melakukan penulisan citra mentah: ini menyalin tata letak ISO ke seluruh perangkat target. Mode ini tidak membuat partisi ext4 di ruang yang tidak terpakai, tidak membuat sesi persistensi, maupun melakukan deployment Penginstal MiniOS. Pilihan sistem berkas di atas berlaku untuk operasi Utilitas Disk yang memformat sistem berkas, bukan untuk tata letak partisi yang disalin oleh penulisan ISO.

Persistensi hanya diaktifkan jika entri boot atau baris perintah kernel memintanya, dan tetap memerlukan media penyimpanan yang dapat ditulis. Lihat [Mode boot](Boot-Modes-id) dan [Persistensi Initrd](Persistence-Internals-id) sebelum mengandalkan perubahan yang tersimpan.
