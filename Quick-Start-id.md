<a id="getting-started-with-minios"></a>
# Memulai MiniOS 🌟

Selamat datang di MiniOS, tempat fleksibilitas dan portabilitas Linux bertemu dengan kemudahan dan kenyamanan penggunaan. Jika Anda baru mengenal MiniOS, panduan lengkap ini akan membantu Anda memulai dan memaksimalkan sistem operasi Anda.

<a id="step-1-choose-the-right-minios-edition"></a>
## Langkah 1: Pilih Edisi MiniOS yang Tepat 📦

MiniOS menawarkan tiga edisi utama, masing-masing disesuaikan untuk kebutuhan spesifik:

- **🚀 Standar** - Andal untuk tugas komputasi harian
- **🧰 Toolbox** - Toolkit untuk power user dengan utilitas sistem lanjutan
- **⚡ Ultra** - Paket lengkap dengan seluruh fitur

Untuk deskripsi detail fitur dan perangkat lunak yang disertakan di setiap edisi, lihat [Tentang MiniOS](About-MiniOS-id).

**Opsi Unduhan:**
- **Situs Resmi**: [minios.dev](https://minios.dev) - Tinjauan lengkap edisi dan unduhan langsung
- **GitHub Releases**: [Rilis terbaru](https://github.com/minios-linux/minios-live/releases) - Semua versi dan catatan rilis

Untuk rincian paket yang termasuk di setiap edisi, lihat [Daftar Paket](Packages-id).

<a id="step-2-create-a-bootable-usb-drive"></a>
## Langkah 2: Buat USB Bootable 🔌

**Metode Instalasi yang Direkomendasikan:**

<a id="windows"></a>
### 🖥️ **Windows**

- **[Rufus](Rufus-id)** ⭐ - Sederhana dan andal
- **[Balena Etcher](Balena-Etcher-id)** ⭐ - GUI lintas platform
- **[Ventoy](Ventoy-id)** ⭐ - Dukungan multi-boot

<a id="linux"></a>
### 🐧 **Linux**

- **[Perintah dd](dd-id)** ⭐ - Alat command-line yang cepat
- **[Balena Etcher](Balena-Etcher-id)** ⭐ - GUI yang ramah pengguna

<a id="macos"></a>
### 🍎 **macOS**

- **[Balena Etcher](Balena-Etcher-id)** ⭐ - GUI mudah digunakan
- **[Perintah dd](dd-id)** ⭐ - Alat terminal bawaan

<a id="from-minios"></a>
### 🏠 **Dari MiniOS**

- **[MiniOS Installer](MiniOS-Installer-id)** - Alat grafis bawaan

**Metode tambahan:** [UNetbootin](UNetbootin-id), [Drive Utility](Drive-Utility-id), [Metode Original](Original-Method-id)

<a id="drive-size-requirements"></a>
### Kebutuhan Ukuran Drive

- **Standar (787 MB)**: minimum 2 GB
- **Toolbox (1,2 GB)**: minimum 4 GB
- **Ultra (1,7 GB)**: minimum 4 GB
- **Ukuran yang disarankan**: 8 GB atau lebih besar untuk penggunaan nyaman dengan persistensi perubahan

**Catatan Penting:**
- Setiap tautan di atas menyediakan instruksi langkah demi langkah yang detail
- Metode yang direkomendasikan (⭐) telah diuji untuk keandalan dan kemudahan penggunaan
- Pilih metode yang paling sesuai dengan sistem operasi dan tingkat pengalaman Anda

<a id="step-3-boot-and-explore"></a>
## Langkah 3: Boot dan Jelajahi 🖥️

Setelah boot dari USB, jelajahi lingkungan desktop MiniOS:

**Fitur utama yang bisa ditemukan**:
- Menu aplikasi (panel kiri bawah)
- Pengaturan dan preferensi sistem
- Manajer file (Thunar)
- Aplikasi pra-instal (browser, office suite, utilitas)
- Opsi kustomisasi desktop

Lingkungan desktop default adalah XFCE, menawarkan keseimbangan antara fitur dan performa.

<a id="step-4-system-configuration"></a>
## Langkah 4: Konfigurasi Sistem 🌐

**Atur bahasa sistem, keyboard, zona waktu, dan preferensi lainnya:**

<a id="using-minios-configurator-recommended"></a>
### 🔧 **Menggunakan MiniOS Configurator** (Direkomendasikan)

**Akses:** Menu Aplikasi → Sistem → Konfigurasi MiniOS

**Pengaturan utama yang dapat Anda atur:**
- **🌍 Bahasa & Locale**: Atur bahasa sistem (misal: `en_US.UTF-8`, `ru_RU.UTF-8`, `pt_BR.UTF-8`)
- **⏰ Zona Waktu**: Atur zona waktu Anda (misal: `Europe/Berlin`, `America/New_York`, `Asia/Tokyo`)
- **⌨️ Keyboard**: Atur layout dan opsi pengalihan (misal: `us,ru` dengan toggle `Alt+Shift`)
- **👤 Pengaturan Pengguna**: Ubah username, nama lengkap, dan grup pengguna
- **🔐 Kata Sandi**: Atur kata sandi aman untuk akun user dan root
- **🖥️ Sistem**: Atur hostname, aktif/nonaktifkan layanan
- **🔧 Lanjutan**: Opsi boot dan perilaku sistem

**Cara menggunakan:**
1. Buka MiniOS Configurator dari menu sistem
2. Navigasi melalui tab untuk mengatur berbagai aspek
3. Simpan perubahan Anda
4. **Reboot untuk menerapkan perubahan** - pengaturan berlaku setelah restart dan bertahan di reboot berikutnya

**Catatan teknis:** MiniOS Configurator akan memodifikasi `/etc/live/config.conf`, yaitu file konfigurasi utama MiniOS yang mengatur perilaku sistem saat boot. Untuk informasi detail tentang parameter konfigurasi dan perilakunya, lihat panduan [Configuration File](Configuration-File-id).

<a id="alternative-command-line-configuration"></a>
### 💻 **Alternatif: Konfigurasi Command Line**

**Perubahan langsung (diterapkan saat itu juga):**
```bash
<a id="set-system-locale-for-current-session"></a>
# Set system locale for current session
sudo localectl set-locale LANG=en_US.UTF-8

<a id="set-keyboard-layout-with-switching"></a>
# Set keyboard layout with switching
sudo localectl set-x11-keymap us,ru pc105 ,dvorak grp:alt_shift_toggle

<a id="set-timezone"></a>
# Set timezone
sudo timedatectl set-timezone Europe/Berlin

<a id="change-user-password"></a>
# Change user password
passwd live
```

**Agar perubahan bertahan setelah reboot:** Gunakan MiniOS Configurator atau edit langsung `/etc/live/config.conf`.

<a id="additional-configuration-options"></a>
### 📋 **Opsi Konfigurasi Lainnya**

- **Edit file langsung**: Edit `/etc/live/config.conf` secara manual untuk pengguna tingkat lanjut
- **Setup saat boot**: Gunakan [Boot Parameters](Boot-Parameters-id) untuk mengatur sistem sebelum mulai
- **Panduan file konfigurasi**: Lihat [Configuration File](Configuration-File-id) untuk referensi config.conf secara detail
- **Pra-instalasi**: Konfigurasi sebelum instalasi dengan [MiniOS Installer](MiniOS-Installer-id)

**Penting:** Perubahan pada `/etc/live/config.conf` (melalui MiniOS Configurator atau edit manual) memerlukan reboot agar berlaku. Alat command line seperti `localectl` dan `timedatectl` akan langsung menerapkan perubahan, namun bisa jadi tidak bertahan setelah reboot tanpa konfigurasi yang tepat.

<a id="step-5-software-installation"></a>
## Langkah 5: Instalasi Perangkat Lunak 🔄

MiniOS menyediakan beberapa cara untuk menginstal perangkat lunak:

<a id="apt-package-manager"></a>
### 📦 **APT Package Manager**

Manajemen paket Debian dasar - gunakan `man apt` untuk referensi perintah secara detail.

<a id="module-system"></a>
### 🔄 **Sistem Modul**

Modul SquashFS lanjutan untuk perangkat lunak yang persisten - lihat panduan [Membuat Modul](Creating-Modules-id).

**Perbedaan utama:** Instalasi APT membutuhkan persistensi agar bertahan setelah reboot, sedangkan modul otomatis persisten.

<a id="step-6-data-persistence"></a>
## Langkah 6: Persistensi Data 💾

**Kabar baik:** MiniOS secara otomatis mengatur persistensi data saat instalasi! File, pengaturan, dan instalasi perangkat lunak Anda akan otomatis tersimpan.

<a id="how-it-works"></a>
### Cara Kerjanya

- **Setup Otomatis**: Semua metode instalasi secara otomatis membuat persistensi
- **Deteksi Cerdas**: Sistem memilih mode persistensi optimal sesuai filesystem drive Anda
- **Portabel**: Data Anda ikut berpindah bersama USB drive

<a id="advanced-configuration"></a>
### Konfigurasi Lanjutan

Untuk pengaturan persistensi kustom, lihat panduan [Configuration File](Configuration-File-id) dan referensi [Boot Parameters](Boot-Parameters-id) secara detail.

<a id="step-7-security-setup"></a>
## Langkah 7: Pengaturan Keamanan 🔐

<a id="default-accounts"></a>
### 👤 **Akun Default**

- **User**: `live` / `evil`
- **Root**: `root` / `toor`

<a id="important-security-steps"></a>
### 🔒 **Langkah Keamanan Penting**

1. **Segera ganti kata sandi** - Kredensial default sudah diketahui publik
2. **Gunakan kata sandi yang kuat dan unik** untuk semua akun

<a id="password-configuration-methods"></a>
### Metode Konfigurasi Kata Sandi

- **🔧 Direkomendasikan**: Gunakan **MiniOS Configurator** (Menu Aplikasi → Sistem → Konfigurasi MiniOS → tab User)
- **💻 Command Line**: `passwd live` dan `sudo passwd root`
- **📋 Lanjutan**: Lihat panduan [Security Hardening](Security-Hardening-id) untuk pengaturan keamanan detail

⚠️ **Jangan pernah gunakan kredensial default pada sistem yang terhubung jaringan!**

<a id="step-8-customization-advanced-topics"></a>
## Langkah 8: Kustomisasi & Topik Lanjutan 🛠️

<a id="basic-customization"></a>
### 🎨 **Kustomisasi Dasar**

- Tema desktop dan wallpaper melalui Pengaturan
- Tata letak panel dan preferensi aplikasi
- Pintasan keyboard dan pengaturan sistem

<a id="advanced-configuration-1"></a>
### 🚀 **Konfigurasi Lanjutan**

- **Boot Parameters**: [Referensi lengkap](Boot-Parameters-id) untuk tuning sistem
- **Performa**: [Panduan optimasi](Performance-Optimization-id) untuk kecepatan lebih baik
- **Hardware**: [Panduan kompatibilitas](Hardware-Compatibility-id) untuk dukungan perangkat

<a id="power-user-features"></a>
### 🔧 **Fitur Power User**

- **Custom Builds**: [Membangun MiniOS](Building-MiniOS-id) dari source
- **Pembuatan Modul**: Pengembangan [modul lanjutan](Creating-Modules-id)
- **Rebuild ISO**: [Merepak sistem live](Rebuilding-ISO-id) menjadi ISO bootable
- **Update Kernel**: Panduan [manajemen kernel](Kernel-Management-id)

<a id="getting-help-community-resources"></a>
## Bantuan & Sumber Daya Komunitas 💬

<a id="documentation"></a>
### 📚 **Dokumentasi**

- **Situs Resmi**: [minios.dev](https://minios.dev) - Berita terbaru dan unduhan
- **Semua Panduan**: Tersedia di koleksi dokumentasi ini

<a id="support-issues"></a>
### 🐛 **Dukungan & Masalah**

- **Laporan Bug**: [GitHub Issues](https://github.com/minios-linux/minios-live/issues)
- **Source Code**: [GitHub Repository](https://github.com/minios-linux/minios-live)

<a id="learning-more"></a>
### 📖 **Belajar Lebih Lanjut**

- **Dokumentasi Debian**: [www.debian.org/doc](https://www.debian.org/doc/) - Karena MiniOS berbasis Debian
- **Dasar Linux**: Tutorial Linux umum berlaku untuk MiniOS

<a id="welcome-to-minios"></a>
## Selamat Datang di MiniOS! 🎉

Sekarang Anda sudah memiliki semua yang dibutuhkan untuk mulai menggunakan MiniOS. Sistem ini menggabungkan kekuatan Linux dengan portabilitas yang praktis - sempurna untuk pemulihan sistem, komputasi portabel, atau penggunaan harian.

**Langkah selanjutnya:** Pilih edisi Anda, buat USB drive, dan mulai eksplorasi! 🚀
