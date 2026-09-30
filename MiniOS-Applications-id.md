<a id="minios-applications"></a>
# MiniOS aplikasi

MiniOS menyediakan alat grafis dan baris perintah untuk konfigurasi, instalasi, sesi, modul, kernel, perangkat lunak, dan pembuatan ulang citra. Alat-alat ini dirancang berdasarkan arsitektur live modular yang dijelaskan di [Tentang MiniOS](About-MiniOS-id).

<a id="availability"></a>
## Ketersediaan

Alat yang tersedia bergantung pada paket yang disertakan dalam citra MiniOS. Periksa sistem live yang sedang berjalan dengan `dpkg-query`, atau tinjau modul citra dan [daftar paket](Package-and-Edition-Contents-id).

Instalasi native mempertahankan pengalaman desktop MiniOS yang sudah dikenal — identitas visual, lingkungan desktop pilihan, dan aplikasi umum — namun tidak menyertakan perangkat lunak manajemen khusus MiniOS yang dirancang untuk arsitektur live. Sesi, modul `.sb`, manajemen kernel modular, dan alur kerja serupa tidak lagi berlaku, sehingga sistem yang terinstal akan menggunakan alat paket, kernel, konfigurasi, dan bootloader Debian standar.

<a id="graphical-tools"></a>
## Alat grafis

| Tugas | Alat | Cakupan | Dokumentasi |
|---|---|---|---|
| Edit pengaturan waktu boot dan sesi baru MiniOS | **Konfigurator MiniOS** | Untuk model konfigurasi live MiniOS. Alat ini menulis pengaturan untuk boot live berikutnya dan tidak langsung mengubah sistem yang sedang berjalan. | [Konfigurator MiniOS](Preconfiguring-MiniOS-id) |
| Deploy MiniOS ke disk lain | **Penginstal MiniOS** | Berjalan dari sesi live MiniOS. Mode live mempertahankan lingkungan live MiniOS secara lengkap; mode native membuat desktop Debian konvensional dan menghapus perangkat lunak khusus MiniOS yang ditujukan untuk operasi live. | [Penginstal MiniOS](MiniOS-Installer-id) |
| Membuat, memilih, mengubah ukuran, menyimpan, atau menghapus sesi persisten | **Manajer Sesi MiniOS** | Hanya untuk sistem live MiniOS. | [Manajemen sesi](Sessions-and-Persistence-id) |
| Paket, aktifkan, inspeksi, atau hapus kernel MiniOS | **Manajer Kernel MiniOS** | Hanya untuk sistem live modular MiniOS. | [Manajemen kernel](Managing-Kernels-id) |
| Instal aplikasi atau buat modul aplikasi dari resep katalog | **Toko Aplikasi MiniOS** | Sistem live MiniOS. Pilih instalasi modul atau langsung ke sistem; persistensi menentukan apakah perubahan langsung bertahan setelah reboot. | [Toko Aplikasi MiniOS](Installing-Software-id) |
| Remaster citra MiniOS yang ada melalui proyek terpandu | **Pembuat Citra MiniOS** | Bekerja dengan konten citra live MiniOS dari sesi live yang berjalan, ISO, atau media optik. Alat ini membuat ISO live baru. | [Pembuat Citra MiniOS](Creating-Custom-MiniOS-Images-id) |
| Inspeksi, buat, aktifkan, dan pilih modul `.sb` | **Manajer Modul MiniOS** | Hanya untuk sistem live MiniOS; komposisi modul dan aktivasi saat runtime bergantung pada model root berlapis `.sb`. | [Manajer Modul MiniOS](Managing-Modules-id) |
| Tulis ISO MiniOS ke USB drive | **Utilitas Disk** | Utilitas disk-image generik yang disertakan dengan MiniOS. Alat ini menulis media bootable; tidak melakukan deployment terkelola seperti Penginstal MiniOS. | [Utilitas Disk](Drive-Utility-id) |
| Jelajahi dokumentasi yang terinstal secara offline | **Bantuan MiniOS** | Membaca dokumentasi yang sudah dikemas tanpa perlu koneksi jaringan. | [Dokumentasi Bantuan MiniOS](Home-id) |

<a id="command-line-tools"></a>
## Alat baris perintah

Sebagian besar alat grafis memiliki padanan baris perintah publik atau backend. Perintah-perintah ini dikirimkan baik dalam paket yang sama dengan aplikasi grafis atau dalam paket pendamping yang diperlukan. Manifest inti bersama mencakup `minios-tools` dan `minios-image-compose`. Perintah lainnya mengikuti ketersediaan paket grafis terkait. Kehadiran mereka di sistem atau citra yang diinstal tertentu tetap harus diperiksa secara langsung.

<a id="deployment-and-sessions"></a>
### Deployment dan sesi

| Tugas | Alat | Lingkup | Dokumentasi |
|---|---|---|---|
| Daftar disk target, pratinjau rencana deployment, atau instalasi MiniOS secara non-interaktif | **`minios-deploy`** | Dijalankan dari sesi live MiniOS. Instalasi memerlukan akses root dan konfirmasi eksplisit; mode native, jika didukung, akan membuat desktop Debian konvensional dari image yang dipilih. | [Deployment via command-line](MiniOS-Installer-id#command-line-deployment); `man minios-deploy` |
| Buat, aktifkan, simpan, ubah ukuran, ekspor, impor, atau hapus sesi persisten | **`minios-session`** | Memerlukan akses root dan sistem live MiniOS dengan penyimpanan persistensi yang kompatibel. | [Referensi perintah sesi](Sessions-and-Persistence-id#command-reference); `man minios-session` |

<a id="kernels-and-images"></a>
### Kernel dan image

| Tugas | Alat | Lingkup | Dokumentasi |
|---|---|---|---|
| Daftar, paketkan, aktifkan, inspeksi, atau hapus kernel | **`minios-kernel`** | Memerlukan akses root dan instalasi live modular MiniOS dengan root MiniOS yang dapat ditulis. | [`minios-kernel` CLI](Managing-Kernels-id#method-2-using-minios-kernel-cli); `man minios-kernel` |
| Remaster pohon konten MiniOS yang sudah ada melalui skrip atau otomatisasi | **`minios-image-compose`** | Beroperasi pada konten image live MiniOS dan menghasilkan ISO yang dapat di-boot. | [Membuat image ISO dari command line](Creating-Custom-MiniOS-Images-id#composing-minios-iso-images-from-the-command-line); `man minios-image-compose` |

<a id="module-workflows"></a>
### Alur kerja modul

| Tugas | Alat | Lingkup | Dokumentasi |
|---|---|---|---|
| Inspeksi modul dan kelola set modul yang sedang berjalan atau yang akan digunakan saat boot berikutnya | **`sb`** | Inspeksi modul juga dapat dilakukan di luar sesi MiniOS yang sedang berjalan. Operasi berjalan dan boot berikutnya memerlukan tata letak modul live MiniOS; perubahan membutuhkan akses root. | [Inspeksi dan ekstrak modul](Managing-Modules-id#inspect-and-extract-modules); [kelola modul yang sedang berjalan dan modul boot berikutnya](Managing-Modules-id#manage-running-and-next-boot-modules); `man sb` |
| Bangun modul dari paket repository atau file lokal`.deb` file | **`apt2sb`** | Membutuhkan akses root dan sesi live MiniOS yang didukung. Paket akan diinstal ke lingkungan build terisolasi, bukan ke root yang sedang berjalan. | [Buat modul dari paket](Managing-Modules-id#create-a-module-from-packages); `man apt2sb` |
| Bangun modul dengan menjalankan skrip instalasi | **`script2sb`** | Membutuhkan akses root dan sesi live MiniOS yang didukung. Skrip berjalan secara non-interaktif di lingkungan build terisolasi. | [Buat modul dari skrip](Managing-Modules-id#create-a-module-from-a-script); `man script2sb` |
| Bangun modul secara interaktif di lingkungan yang telah disiapkan | **`chroot2sb`** | Membutuhkan akses root dan sesi live MiniOS yang didukung. Gunakan fitur ini jika instalasi memerlukan konfirmasi atau perubahan manual. | [Buat modul secara interaktif](Managing-Modules-id#create-a-module-interactively); `man chroot2sb` |
| Konversi antara pohon direktori dan`.sb` modul | **`dir2sb`**, **`sb2dir`** | Konversi biasa tidak memerlukan root dan dapat dijalankan di luar sesi live. Ekstraksi dan pengemasan ulang secara utuh dengan pemilik asli dan file khusus membutuhkan akses root; alur kerja grafis akan meminta autentikasi administrator. | [Buat](Managing-Modules-id#create-a-module-from-a-directory) atau [ekstrak](Managing-Modules-id#inspect-and-extract-modules) modul; `man dir2sb`, `man sb2dir` |
| Tangkap perubahan yang memenuhi syarat dari layer sesi yang dapat ditulis ke dalam modul | **`savechanges`** | Membutuhkan akses root dan sesi live MiniOS yang sedang berjalan dengan backend layer yang dapat ditulis yang didukung. | [Tangkap perubahan sesi saat ini](Managing-Modules-id#capture-current-session-changes); `man savechanges` |

<a id="storage-workflows"></a>
### Alur kerja penyimpanan

| Tugas | Alat | Cakupan | Dokumentasi |
|---|---|---|---|
| Baca atau tulis citra disk, format perangkat, atau timpa perangkat | **`driveutility-read`**, **`driveutility-write`**, **`driveutility-format`**, **`driveutility-wipe`** | Operasi disk generik. Penulisan, format, dan penghapusan bersifat destruktif dan biasanya memerlukan akses root. | [Utilitas Disk](Drive-Utility-id); `man driveutility-read`, `man driveutility-write`, `man driveutility-format`, `man driveutility-wipe` |

Untuk perubahan pada daftar paket sumber, kernel, artefak boot, atau seluruh rantai modul, gunakan sistem build sumber daripada alat pembuatan ulang citra. Lihat [Membangun MiniOS](Building-MiniOS-id).
