<a id="updating-minios"></a>
# Memperbarui MiniOS

Untuk instalasi **klasik (Native)**, gunakan APT untuk memperbarui paket yang terpasang. Anda tidak memerlukan ISO baru atau instalasi baru. Bagian selanjutnya dalam pengantar ini berlaku untuk **sistem live modular**, termasuk yang terpasang di disk internal.

::: warning Memindahkan sistem live modular ke rilis baru
Anda tidak dapat meng-upgrade sistem live modular ke rilis MiniOS lain menggunakan `dist-upgrade`. Instal rilis baru, lalu migrasikan file dan pengaturan yang ingin Anda pertahankan.
:::

<a id="apt-is-allowed"></a>
## APT boleh digunakan

MiniOS tidak memblokir atau melarang APT. Anda dapat menginstal dan memperbarui paket Debian jika diperlukan:

```bash
sudo apt update
sudo apt upgrade
```

<a id="modular-live-minios"></a>
### MiniOS live modular

Dalam sesi MiniOS live, APT menulis file paket dan metadata paket ke lapisan yang dapat ditulis. Jika menggunakan persistensi, perubahan tersebut dapat tetap ada setelah reboot. Modul `.sb`hanya-baca di bawah lapisan tersebut tidak berubah; file yang diperbarui dalam sesi hanya menimpa file dari modul.

Ini adalah pemeliharaan paket **di dalam sesi tersebut**, bukan pembaruan MiniOS.
Proses ini juga menghabiskan ruang persistensi dan dapat membuat sesi sangat berbeda dari image yang dipublikasikan. Sesi baru tetap dimulai dengan kumpulan paket yang terdapat dalam modul MiniOS.

Jangan ubah sumber APT ke rilis Debian lain lalu jalankan `upgrade`, `full-upgrade`, atau `dist-upgrade` dengan harapan mendapatkan rilis MiniOS yang lebih baru.
Tindakan itu menghasilkan keadaan sistem campuran; tindakan tersebut tidak mereplikasi kumpulan modul, file boot, pilihan firmware, paket MiniOS, atau pilihan lain dari rilis MiniOS yang dipublikasikan.

<a id="after-native-conversion"></a>
### Setelah konversi native

Instalasi native yang dibuat dengan Penginstal MiniOS adalah desktop Debian konvensional, bukan sistem live modular MiniOS. Instalasi ini mempertahankan pengalaman desktop MiniOS yang familier, termasuk lingkungan desktop yang dipilih, identitas visual, dan aplikasi umum, sementara perangkat lunak live khusus MiniOS dihapus. Sistem yang dihasilkan memiliki sistem file root yang dapat ditulis: APT memperbarui paket seperti biasa, kernel dikelola melalui paket Debian, dan bootloader serta initramfs yang terinstal menggunakan alur kerja Debian konvensional.

Karena itu, model upgrade rilis MiniOS tidak berlaku untuk sistem yang telah dikonversi tersebut. Identitas visual MiniOS dan perangkat lunak desktop umum dapat dipertahankan, sementara pemeliharaan selanjutnya mengikuti model Debian standar, bukan alur kerja modul/sesi MiniOS.

<a id="moving-to-a-newer-minios-release"></a>
## Beralih ke rilis MiniOS yang lebih baru

Jika Anda beralih dari versi 5.1.1 atau 6.0.0–6.0.4, ikuti [panduan langkah demi langkah untuk MiniOS 6.0.5](Migrating-to-MiniOS-6-0-5-id).

Perlakukan rilis MiniOS yang lebih baru sebagai sistem terpisah:

1. Unduh dan [verifikasi](Verifying-Downloads-id) image baru.
2. Cadangkan file penting, konfigurasi, modul pengguna, dan sesi persisten seperti yang dijelaskan di [Mencadangkan MiniOS](Backing-Up-MiniOS-id).
3. Instal rilis baru menggunakan [metode instalasi](Installation-Methods-id) yang sesuai.
4. Boot sistem dengan sesi baru terlebih dahulu, lalu verifikasi perangkat keras dan aplikasi yang Anda perlukan.
5. Migrasikan file pribadi dan konfigurasi tertentu. Jika Session Manager dapat mengekspor sesi lama, impor arsipnya dan biarkan pemeriksaan kompatibilitas berjalan, alih-alih menyalin penyimpanan sesi yang sedang digunakan secara manual.
6. Bangun ulang atau instal ulang modul kustom jika belum diketahui kompatibel dengan rilis tujuan.

Pertahankan instalasi lama atau cadangannya sampai rilis baru selesai diuji.
Jangan gabungkan modul dasar, file boot, file kernel, atau file initramfs dari rilis MiniOS yang berbeda untuk membuat peningkatan versi.

<a id="modules-and-kernels-are-separate-maintenance-tasks"></a>
## Modul dan kernel merupakan tugas pemeliharaan terpisah

Modul buatan pengguna `.sb` dapat diganti atau dibangun ulang secara terpisah jika memang diperlukan. Tindakan ini mengubah lapisan kustomisasi; bukan rilis MiniOS. Lihat [Mengelola modul](Managing-Modules-id).

Kernel MiniOS juga dikelola sebagai satu set modul kernel, `vmlinuz`, dan initramfs yang terkoordinasi. Gunakan [Mengelola kernel](Managing-Kernels-id) untuk operasi tersebut. Memperbarui hanya paket `linux-image` dengan APT bukanlah alur kerja pengelolaan kernel MiniOS, dan mengubah kernel tidak memperbarui rilis MiniOS.
