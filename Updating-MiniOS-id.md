<a id="updating-minios"></a>
# Memperbarui MiniOS

Cara memperbarui bergantung pada cara MiniOS diinstal. Kedua jenis dapat dijalankan dari drive USB atau disk internal.

- **Klasik (Native)**: sistem melakukan boot dari sistem file root biasa yang dapat ditulis. Perbarui paket dengan APT.
- **Modular (Live)**: sistem melakukan boot dari `.sb`modul terkompresi. Anda dapat memperbarui paket dalam satu sesi atau menginstal image baru untuk mengubah rilis MiniOS.

Jika Anda tidak yakin, jalankan `findmnt -no FSTYPE /`. Di MiniOS, `aufs` atau `overlay` biasanya menunjukkan sistem live. Sistem file root seperti `ext4` atau `btrfs` biasanya menunjukkan instalasi klasik. Sesi live yang disimpan dalam direktori juga dapat disebut `native` di Session Manager. Nama tersebut menjelaskan cara perubahan disimpan, bukan jenis instalasinya.

<a id="classic-native-installation-update-with-apt"></a>
## Instalasi Classic (Native): perbarui dengan APT

**Anda tidak perlu mengunduh ISO baru, mengganti image, atau menginstal ulang sistem.** Instalasi Native melakukan boot dari sistem file root yang dapat ditulis dan tidak lagi menggunakan image MiniOS. Jalankan:

```bash
sudo apt update
sudo apt upgrade
```

APT menginstal pembaruan yang tersedia untuk paket terinstal dari repositori yang diaktifkan. Tinjau perubahan yang diajukan sebelum mengonfirmasi. Jika image MiniOS yang lebih baru menyertakan aplikasi yang belum Anda miliki, instal aplikasi yang diinginkan secara terpisah. **Untuk pembaruan rutin pada instalasi Native, Anda dapat berhenti sampai di sini.**

<a id="live-update-packages-in-one-session"></a>
## Live: perbarui paket dalam satu sesi

Anda dapat menjalankan perintah APT yang sama dalam sesi live. File yang diperbarui akan menggantikan file di modul hanya-baca dan menggunakan ruang di lapisan yang dapat ditulis. Simpan sesi agar perubahan tetap tersimpan setelah reboot. Sesi baru tetap menggunakan paket dari modul asli.

<a id="live-move-to-a-new-minios-release"></a>
## Live: beralih ke rilis MiniOS baru

MiniOS tidak mendukung peningkatan instalasi modular secara langsung. Mengubah sumber APT dan menjalankan `dist-upgrade` tidak akan mengganti modul dan file boot. Jangan salin direktori `minios/` baru ke direktori lama. Cara paling aman untuk beralih ke rilis baru adalah menginstalnya di drive kedua, lalu mentransfer file Anda. Jangan hapus data apa pun di drive lama sebelum Anda menguji drive baru.

<a id="1-save-your-work-on-the-old-system"></a>
### 1. Simpan pekerjaan Anda di sistem lama

Di sistem live modular, jalankan perintah berikut sebelum mematikan sistem untuk mencatat rilis, edisi, dan sesi saat ini:

```bash
cat /etc/minios-release
sudo minios-session running
sudo minios-session list
```

1. Salin dokumen dan file tersembunyi penting, seperti profil browser dan kunci SSH, ke perangkat lain. Sertakan file yang disimpan di luar direktori home atau di partisi terpisah. Buka beberapa file dari cadangan untuk memeriksanya.
2. Catat aplikasi yang Anda instal. Simpan modul kustom, resep build, serta perubahan apa pun pada `minios/config.conf` atau menu boot sebagai referensi.
3. Jika Anda bekerja di RAM, simpan perubahan sebelum mematikan sistem. Untuk sesi SquashFS, gunakan **Simpan Sekarang**. Session Manager tidak dapat mengekspor sesi SquashFS. Untuk Persistence Plugin Ventoy, cadangkan image persistence terpisah beserta konfigurasi Ventoy secara terpisah.

::: warning Sebelum membuka container DynFileFS yang lebih lama
Matikan sistem lama dan cadangkan **seluruh container yang terpisah**, termasuk semua bagiannya. Mount pertama yang dapat ditulis pada container format 400 atau 500 dapat mengonversinya langsung ke format 600. Tool versi lama tidak dapat membukanya kembali. Jika ukuran split berupa angka ganjil dalam MiB, konversi akan ditolak. Gunakan sistem lama untuk menyalin file Anda.
:::

Jika ingin memigrasikan sesi, selesaikan ekspor yang dijelaskan di bawah ini **sebelum menggunakan kembali drive lama**. Jika Anda hanya memiliki satu drive USB, buat [cadangan seluruh perangkat](Backing-Up-MiniOS-id) dari sistem lain. Menulis ISO baru dapat menghapus seluruh drive, termasuk sesi dan file biasa.

<a id="2-install-and-test-the-new-release"></a>
### 2. Instal dan uji rilis baru

1. Periksa [kompatibilitas perangkat keras](Hardware-Compatibility-id) dan pilih edisi serta arsitektur. Unduh ISO dan file `.iso.sha256` yang sesuai dari rilis [MiniOS](https://github.com/minios-linux/minios-live/releases). [Verifikasi unduhan](Verifying-Downloads-id) sebelum menulis image.
2. Putuskan sambungan drive lama dan drive cadangan sebelum menulis ke drive baru. Periksa model dan kapasitas target. Pilih [metode instalasi](Installation-Methods-id). Untuk mempertahankan sesi bernomor dan `.sb` modul, pilih **Live** di [Penginstal MiniOS](MiniOS-Installer-id) dan gunakan penyimpanan yang dapat ditulisi.
3. Boot dari drive baru dengan **Mulai tanpa menyimpan**. Jalankan `cat /etc/minios-release` dan periksa apakah versi dan edisinya sesuai dengan image yang dipilih. Uji tampilan, jaringan, suara, dan akses ke disk. Perubahan yang dibuat saat boot sementara ini akan hilang.
4. Boot ulang dan pilih **Mulai sesi baru**. Buat file uji di direktori home, simpan sesi jika diperlukan, lalu boot ulang ke sesi yang sama. Pastikan file tersebut masih ada sebelum memulihkan data.

<a id="3-restore-your-files-and-applications"></a>
### 3. Pulihkan file dan aplikasi Anda

Mulailah dengan file pribadi. Instal ulang aplikasi di sistem baru, tutup aplikasi tersebut, lalu pulihkan hanya setelan yang diperlukan. Misalnya, pulihkan profil browser alih-alih mengganti seluruh `~/.config`. Cara ini tetap berfungsi meskipun sesi lama tidak kompatibel.

Terapkan kembali perubahan boot dan konfigurasi satu per satu pada file baru. Pastikan kernel, initramfs, dan modul dasar berasal dari rilis yang sama. Sebelum tidak lagi menggunakan drive lama, mulai ulang sistem hanya dengan drive baru yang terhubung. Buka dokumen Anda, periksa aplikasi, dan pastikan perubahan baru tetap tersimpan setelah sistem dimulai ulang.

<a id="optional-recover-a-saved-session"></a>
## Opsional: pulihkan sesi tersimpan

Jika Anda perlu memulihkan lebih dari sekadar file satu per satu, coba cara ini pada **salinan**. Simpan sesi baru sebagai cadangan. Langkah-langkah ini memerlukan Session Manager dan sesi yang didukung serta tidak aktif.

Di drive lama, pilih **Mulai tanpa menyimpan** (disebut **Mulai baru** pada rilis yang lebih lama). Periksa kembali nomor sesinya:

```bash
sudo minios-session list
```

Contoh berikut mengekspor sesi 3 ke drive terpisah yang dipasang di `/media/live/BACKUP`. Ganti dengan nomor dan titik pemasangan Anda sendiri.

```bash
sudo minios-session export 3 /media/live/BACKUP/session-3.tar.zst
```

Arsip berisi **file yang tidak dienkripsi**, meskipun sesi menggunakan LUKS. Lindungi cadangan tersebut. Secara default, proses impor membuat sesi yang tidak dienkripsi. Jika Anda memerlukan enkripsi, pilih LUKS secara eksplisit seperti yang dijelaskan di [Sesi dan persistensi](Sessions-and-Persistence-id).

Boot dari drive baru, pasang cadangan, lalu coba impor biasa:

```bash
sudo minios-session import /media/live/BACKUP/session-3.tar.zst
```

Jika versi, edisi, atau sistem berkas union berbeda, impor biasa mungkin menolak arsip. Anda dapat kembali menggunakan metode pemulihan file di atas. Untuk mencoba arsip dalam sesi terpisah meskipun ada ketidakcocokan, gunakan:

```bash
sudo minios-session import /media/live/BACKUP/session-3.tar.zst --auto-convert
```

`--auto-convert` memilih mode penyimpanan yang sesuai. Tindakan ini **tidak** memutakhirkan perangkat lunak di sesi tersebut. Catat nomor sesi **baru** yang ditampilkan setelah proses berhasil. Boot ulang, buka **Pilih sesi yang disimpan** lalu pilih nomor tersebut. Jika muncul peringatan ketidakcocokan, Anda dapat kembali ke daftar atau mereset salinan yang diimpor:

- **Reset, pertahankan data** menghapus aplikasi yang terpasang bersama sistem dan mereset pengaturan sistem biasa. Pilih opsi ini jika Anda tidak yakin pengaturan lama masih sesuai.
- **Reset, pertahankan pengaturan** menghapus aplikasi yang terpasang bersama sistem, tetapi mempertahankan pengaturan sistem. Gunakan opsi ini hanya jika Anda yakin pengaturan tersebut masih sesuai.

Kedua opsi mempertahankan `/home`, `/root`, akun, kata sandi, dan pengaturan pribadi. Proses reset memerlukan ruang untuk salinan kedua dari data yang dipertahankan. Jika pengaturan lama menimbulkan masalah, boot dari sesi baru dan pulihkan file secara selektif.

<a id="updating-live-modules-and-the-kernel"></a>
## Memperbarui modul live dan kernel

Anda dapat mengganti modul kustom satu per satu tanpa mengubah rilis MiniOS. Buat ulang modul yang berisi catatan paket untuk sistem target. Jangan gabungkan file status lama `dpkg` dengan catatan per paket. Uji modul yang hanya berisi data satu per satu. Lihat [Mengelola modul](Managing-Modules-id).

Untuk pembaruan kernel live, gunakan modul kernel, `vmlinuz` dan initramfs secara bersamaan. Menginstal paket `linux-image` dengan APT dalam sesi live tidak memperbarui kernel yang dijalankan oleh bootloader. Ikuti [Mengelola kernel](Managing-Kernels-id).
