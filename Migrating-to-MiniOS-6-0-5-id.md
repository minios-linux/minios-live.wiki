<a id="moving-from-minios-511-or-600604-to-605"></a>
# Beralih dari MiniOS 5.1.1 atau 6.0.0–6.0.4 ke 6.0.5

Cara memperbarui bergantung pada mode instalasi, meskipun Anda melakukan boot dari disk internal.

<a id="classic-native-installation-update-with-apt"></a>
## Instalasi Classic (Native): perbarui dengan APT

**Anda tidak perlu mengunduh ISO baru, mengganti image, atau menginstal ulang sistem.** Instalasi Native melakukan boot dari sistem file root yang dapat ditulis dan tidak lagi menggunakan image MiniOS. Jalankan:

```bash
sudo apt update
sudo apt upgrade
```

APT akan menginstal pembaruan yang tersedia untuk paket terinstal dari repositori yang diaktifkan. Aplikasi yang ditambahkan ke ISO 6.0.5 tidak otomatis diinstal hanya karena ada di image tersebut. Instal aplikasi yang Anda inginkan secara terpisah. **Jika Anda menggunakan Native, Anda bisa berhenti di sini.**

<a id="modular-live-installation-move-to-a-new-image"></a>
## Instalasi live modular: beralih ke image baru

Jika Anda melakukan boot dari `.sb` modul, Anda dapat langsung beralih ke **6.0.5**. Anda tidak perlu menginstal rilis perantara. Cara paling aman adalah memasang 6.0.5 di drive USB kedua, memulai sesi baru, lalu menyalin file Anda. Jangan hapus drive lama sebelum Anda menguji drive baru.

Upgrade langsung di tempat tidak didukung, bahkan dari 6.0.4. `apt upgrade` mengubah paket di sistem saat ini. Cara ini tidak mengganti modul MiniOS yang hanya-baca atau file boot. Jangan salin direktori `minios/` yang baru untuk menimpa direktori lama.

<a id="1-save-your-work-on-the-old-system"></a>
## 1. Simpan pekerjaan Anda di sistem lama

Di sistem live modular, jalankan perintah berikut sebelum mematikan sistem untuk mencatat rilis, edisi, dan sesi saat ini:

```bash
cat /etc/minios-release
sudo minios-session running
sudo minios-session list
```

1. Salin dokumen dan file tersembunyi yang penting, seperti profil browser dan kunci SSH, ke perangkat lain. Sertakan file yang disimpan di luar direktori home atau di partisi terpisah. Buka beberapa file dari cadangan untuk memastikannya berfungsi.
2. Catat aplikasi yang Anda instal. Simpan modul kustom, resep build-nya, serta perubahan pada `minios/config.conf` atau menu boot sebagai referensi.
3. Jika Anda bekerja di RAM, simpan perubahan sebelum mematikan sistem. Untuk sesi SquashFS, gunakan **Simpan Sekarang**. Session Manager tidak dapat mengekspor sesi SquashFS. Untuk Ventoy Persistence Plugin, cadangkan image persistence terpisah dan konfigurasi Ventoy secara terpisah.

::: warning Sebelum membuka container DynFileFS 5.1.1 di MiniOS 6
Matikan sistem lama, lalu cadangkan **seluruh container terpisah**, termasuk semua bagiannya. Pemasangan pertama dengan akses tulis pada container format 400 atau 500 dapat mengonversinya ke format 600 tanpa memindahkannya. Tool versi lama tidak dapat membukanya kembali. Jika ukuran pemisahan berupa angka ganjil dalam MiB, konversi akan ditolak. Gunakan sistem lama untuk menyalin file Anda.
:::

Jika ingin memigrasikan sesi, selesaikan ekspor yang dijelaskan di bawah ini **sebelum menggunakan kembali drive lama**. Jika Anda hanya memiliki satu drive USB, buat [cadangan seluruh perangkat](Backing-Up-MiniOS-id) dari sistem lain. Menulis ISO baru dapat menghapus seluruh isi drive, termasuk sesi dan file biasa.

<a id="2-install-and-test-605"></a>
## 2. Instal dan uji 6.0.5

1. Unduh ISO dan file yang sesuai `.iso.sha256` dari [MiniOS rilis 6.0.5](https://github.com/minios-linux/minios-live/releases/tag/v6.0.5). [Verifikasi unduhan](Verifying-Downloads-id) menggunakan nama file 6.0.5 yang sebenarnya. Pada mesin 32-bit yang lebih lama, periksa [kompatibilitas perangkat keras](Hardware-Compatibility-id): Debian 13 i386 memerlukan SSE2.
2. Putuskan sambungan drive lama dan cadangan sebelum menulis ke drive baru. Periksa model dan kapasitas target. Pilih [metode instalasi](Installation-Methods-id). Untuk mempertahankan sesi bernomor dan `.sb` modul, pilih **Live** di [Penginstal MiniOS](MiniOS-Installer-id) dan gunakan penyimpanan yang dapat ditulis.
3. Untuk instalasi live, boot dari drive baru menggunakan **Mulai tanpa menyimpan**. Periksa `cat /etc/minios-release` untuk `VERSION="6.0.5"`. Uji tampilan, jaringan, suara, dan akses ke disk Anda. Perubahan yang dibuat selama boot sementara ini akan hilang.
4. Boot ulang dan pilih **Mulai sesi baru**. Buat file uji di direktori home Anda, simpan sesi jika diperlukan, lalu boot ulang ke sesi yang sama. Pastikan file tersebut masih ada sebelum memulihkan data Anda.

<a id="3-restore-your-files-and-applications"></a>
## 3. Pulihkan file dan aplikasi Anda

Untuk **5.1.1**, mulai dengan file pribadi. Instal ulang aplikasi di 6.0.5, tutup aplikasi tersebut, lalu pulihkan hanya pengaturan yang Anda perlukan. Misalnya, pulihkan profil browser alih-alih mengganti seluruh `~/.config`. Untuk **6.0.0–6.0.4**, pendekatan yang sama tetap dapat digunakan meskipun sesi lama ditandai tidak kompatibel.

Terapkan kembali perubahan boot dan konfigurasi satu per satu ke file baru. Pertahankan kernel, initramfs, dan modul dasar 6.0.5 secara bersamaan. Bangun ulang modul kustom yang menyimpan catatan paket untuk sistem baru: jangan mencampur file status lama`dpkg` dengan catatan per paket. Uji modul yang hanya berisi data satu per satu. Lihat [Mengelola modul](Managing-Modules-id).

<a id="optional-recover-a-saved-session"></a>
## Opsional: pulihkan sesi tersimpan

Jika Anda perlu memulihkan lebih dari sekadar file satu per satu, coba langkah ini pada **salinan**. Simpan sesi baru 6.0.5 sebagai cadangan. Langkah-langkah ini memerlukan Session Manager dan sesi tidak aktif yang didukung.

Di drive lama, pilih **Mulai baru** di 5.1.1 atau **Mulai tanpa menyimpan** di 6.0.x. Periksa kembali nomor sesi:

```bash
sudo minios-session list
```

Contoh berikut mengekspor sesi 3 ke drive terpisah yang dipasang di `/media/live/BACKUP`. Ganti nomor sesi dan titik pemasangan sesuai kebutuhan.

```bash
sudo minios-session export 3 /media/live/BACKUP/session-3.tar.zst
```

Arsip berisi **file yang tidak dienkripsi**, meskipun sesi menggunakan LUKS. Lindungi cadangan tersebut. Secara default, proses impor membuat sesi yang tidak dienkripsi. Jika Anda memerlukan enkripsi, pilih LUKS secara eksplisit seperti yang dijelaskan di [Sesi dan persistensi](Sessions-and-Persistence-id).

Lakukan boot dari drive baru, pasang cadangan, lalu coba impor biasa:

```bash
sudo minios-session import /media/live/BACKUP/session-3.tar.zst
```

Jika versi, edisi, atau filesystem union berbeda, proses impor biasa mungkin menolak arsip. Anda dapat menggunakan kembali metode pemulihan file di atas. Untuk mencoba arsip dalam sesi terpisah meskipun ada ketidakcocokan, gunakan:

```bash
sudo minios-session import /media/live/BACKUP/session-3.tar.zst --auto-convert
```

`--auto-convert` memilih mode penyimpanan yang sesuai. Cara ini **tidak** meng-upgrade software di dalam sesi. Catat nomor sesi **baru** yang ditampilkan setelah proses berhasil. Lakukan boot ulang, buka **Pilih sesi yang disimpan** dan pilih nomor tersebut. Jika muncul peringatan ketidakcocokan, Anda dapat kembali ke daftar atau mereset salinan yang diimpor:

- **Reset, pertahankan data** menghapus aplikasi yang diinstal oleh sistem dan mereset pengaturan sistem biasa. Opsi ini disarankan saat beralih dari 5.1.1.
- **Reset, pertahankan pengaturan** menghapus aplikasi yang diinstal oleh sistem, tetapi mempertahankan pengaturan sistem. Gunakan opsi ini hanya jika Anda yakin pengaturan tersebut masih sesuai.

Kedua opsi mempertahankan `/home`, `/root`, akun, kata sandi, dan pengaturan pribadi. Proses reset memerlukan ruang untuk membuat salinan kedua dari data yang dipertahankan. Jika pengaturan lama menimbulkan masalah, lakukan boot dari sesi baru dan pulihkan file yang diperlukan saja.

Sebelum tidak lagi menggunakan drive lama, lakukan satu kali boot ulang hanya dengan drive baru yang tersambung. Buka dokumen Anda, periksa aplikasi, dan pastikan perubahan baru tetap tersimpan setelah boot ulang.
