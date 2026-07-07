<a id="kernel-management-in-minios"></a>
# Manajemen Kernel di MiniOS 🔧

<a id="why-replace-the-kernel"></a>
## 🤔 Mengapa Mengganti Kernel?

MiniOS sudah dilengkapi dengan kernel bawaan, namun ada beberapa alasan mengapa Anda mungkin ingin menggantinya:

<a id="different-debian-kernel-flavours"></a>
### 🔧 **Varian Kernel Debian yang Berbeda**

Debian menyediakan beberapa varian kernel yang dioptimalkan untuk berbagai kebutuhan:

- **`linux-image-6.12.38+deb13-amd64`** - Kernel standar untuk sistem 64-bit (default di MiniOS)
- **`linux-image-6.12.38+deb13-rt-amd64`** - Kernel real-time untuk aplikasi yang membutuhkan waktu respons sangat cepat
- **`linux-image-6.12.38+deb13-cloud-amd64`** - Dioptimalkan untuk lingkungan cloud dan virtualisasi

> **📝 Catatan:** Nomor versi (seperti `6.12.38+deb13`) dapat berubah sesuai pembaruan. Untuk melihat kernel yang tersedia saat ini:
> ```bash
> apt search linux-image-.*-amd64
> apt search linux-image-.*-rt-amd64
> apt search linux-image-.*-cloud-amd64
> ```

<a id="specialized-use-cases"></a>
### 🎯 **Kasus Penggunaan Khusus**

- **Komputasi real-time** - Kernel RT untuk produksi audio, kontrol industri
- **Gaming dan latensi rendah** - Kernel kustom dengan optimasi untuk gaming
- **Penguatan keamanan** - Kernel dengan patch keamanan tambahan (seperti grsecurity, dll.)
- **Kompatibilitas perangkat keras** - Kernel terbaru untuk dukungan perangkat keras terkini
- **Tuning performa** - Kernel yang dikompilasi khusus dengan optimasi tertentu

<a id="custom-kernel-features"></a>
### 🛠️ **Fitur Kernel Kustom**

- **Patch kustom** - Terapkan patch spesifik untuk perangkat keras atau kebutuhan Anda
- **Modul kernel** - Tambahkan dukungan untuk perangkat keras atau filesystem khusus
- **Optimasi kompilasi** - Build dengan flag optimasi yang berbeda
- **Optimasi ukuran** - Hapus driver yang tidak diperlukan untuk memperkecil ukuran kernel

<a id="common-scenarios"></a>
### 📈 **Skenario Umum**

- **Workstation produksi audio** - Gunakan kernel RT untuk latensi audio minimal
- **Sistem gaming** - Terapkan patch dan optimasi khusus gaming
- **Lingkungan server** - Gunakan kernel yang dioptimalkan untuk cloud demi virtualisasi yang lebih baik
- **Perangkat keras lawas** - Gunakan kernel lama untuk kompatibilitas dengan sistem lama
- **Sistem pengembangan** - Uji aplikasi dengan berbagai versi kernel

---

<a id="minios-kernel-manager-overview"></a>
## ⚙️ Ikhtisar MiniOS Kernel Manager

MiniOS menyediakan dua alat untuk manajemen kernel:

1. **🖥️ MiniOS Kernel Manager (GUI):** Aplikasi grafis yang ramah pengguna untuk memaketkan, menginstal, dan mengelola kernel
2. **⌨️ minios-kernel (CLI):** Alat baris perintah untuk pengguna tingkat lanjut dan otomasi

Kedua alat ini secara otomatis menangani:
- **Pemaketan kernel** ke format SquashFS
- **Pembuatan initramfs** dengan driver dan skrip boot yang sesuai
- **Instalasi** ke repositori kernel MiniOS
- **Pembaruan konfigurasi bootloader**
- **Aktivasi dan penggantian kernel**

<a id="important-considerations"></a>
### ⚠️ **Hal Penting yang Perlu Diperhatikan:**

- **🔑 Hak Akses Administrator:** Kedua alat memerlukan hak administrator dan akan meminta autentikasi melalui PolicyKit
- **🔗 Kompatibilitas Kernel:** Pastikan kernel kompatibel dengan MiniOS. Disarankan menggunakan kernel dari repositori
- **💾 Direktori MiniOS:** Alat akan otomatis mendeteksi direktori MiniOS (`/minios/`) dan memverifikasi izin menulis
- **🔄 Pembaruan Otomatis:** Konfigurasi bootloader akan diperbarui otomatis saat kernel diaktifkan

---

<a id="method-1-using-minios-kernel-manager-gui"></a>
## 🖥️ Metode 1: Menggunakan MiniOS Kernel Manager (GUI)

Manajer kernel grafis menyediakan antarmuka intuitif untuk semua operasi kernel.

<a id="steps"></a>
### 📝 **Langkah-langkah:**

<a id="1-launch-the-application"></a>
#### 1. 🚀 **Jalankan Aplikasi**

```bash
minios-kernel-manager
```

Atau cari "MiniOS Kernel Manager" di menu aplikasi Anda.

<a id="2-package-a-new-kernel"></a>
#### 2. 📦 **Paket Kernel Baru**

**Menggunakan Tab Package Kernel:**

1. **Pilih Sumber Kernel:**
   - **Paket Manual:** Telusuri dan pilih paket kernel `.deb` lokal
   - **Repositori:** Pilih dari kernel yang tersedia di repositori Debian/Ubuntu

2. **Konfigurasi Kompresi:**
   - Pilih kompresi SquashFS: `zstd` (disarankan), `lz4`, `lzo`, `xz`, atau `gzip`

3. **Paket Kernel:**
   - Klik tombol "Package Kernel"
   - Pantau progres di log pemaketan
   - File akan otomatis diinstal ke repositori MiniOS

<a id="3-manage-installed-kernels"></a>
#### 3. 🔄 **Kelola Kernel Terinstal**

**Menggunakan Tab Manage Kernels:**

1. **Lihat Kernel yang Tersedia:**
   - Lihat semua kernel yang sudah dipaketkan beserta statusnya:
     - **ACTIVE:** Kernel yang sedang dikonfigurasi
     - **RUNNING:** Kernel yang sedang dijalankan
     - **AVAILABLE:** Tersedia untuk diaktifkan

2. **Aktifkan Kernel:**
   - Klik kanan pada kernel lalu pilih "Activate Kernel"
   - Konfirmasi dialog aktivasi
   - Konfigurasi bootloader akan diperbarui otomatis

3. **Hapus Kernel:**
   - Klik kanan pada kernel yang tidak aktif lalu pilih "Delete Kernel"
   - Konfirmasi penghapusan (tidak dapat dibatalkan)

---

<a id="method-2-using-minios-kernel-cli"></a>
## ⌨️ Metode 2: Menggunakan minios-kernel (CLI)

Alat baris perintah menyediakan kemampuan manajemen kernel yang dapat diotomasi melalui skrip.

<a id="administrative-privileges-required"></a>
### ⚠️ **Hak Akses Administrator Diperlukan:**

Alat CLI memerlukan hak akses root dan akan memeriksa secara otomatis. Jalankan perintah dengan `sudo` atau melalui `pkexec`:

```bash
sudo minios-kernel list
<a id="or"></a>
# or
pkexec minios-kernel activate 6.12.38+deb13-amd64
```

<a id="basic-commands"></a>
### 📝 **Perintah Dasar:**

<a id="1-list-available-kernels"></a>
#### 1. 📋 **Daftar Kernel yang Tersedia**

```bash
sudo minios-kernel list
```

Menampilkan semua kernel yang sudah dipaketkan beserta statusnya.

<a id="2-package-a-kernel"></a>
#### 2. 📦 **Paket Kernel**

**Dari Repositori:**
```bash
sudo minios-kernel package --repo linux-image-6.12.38+deb13-amd64 -o /tmp/kernel-output
```

**Dari File .deb Lokal:**
```bash
sudo minios-kernel package --deb /path/to/kernel.deb -o /tmp/kernel-output
```

**Dengan Kompresi Kustom:**
```bash
sudo minios-kernel package --repo linux-image-6.12.38+deb13-rt-amd64 --sqfs-comp lz4 -o /tmp/kernel-output
```

<a id="3-activate-a-kernel"></a>
#### 3. 🔄 **Aktifkan Kernel**

```bash
sudo minios-kernel activate 6.12.38+deb13-amd64
```

<a id="4-delete-a-kernel"></a>
#### 4. 🗑️ **Hapus Kernel**

```bash
sudo minios-kernel delete 6.12.38+deb13-amd64
```

<a id="5-check-status"></a>
#### 5. 📊 **Cek Status**

```bash
sudo minios-kernel status
```

Menampilkan status direktori MiniOS dan informasi kernel saat ini.

<a id="6-show-kernel-information"></a>
#### 6. ℹ️ **Tampilkan Informasi Kernel**

```bash
sudo minios-kernel info                           # Information about current active kernel
sudo minios-kernel info 6.12.38+deb13-amd64     # Information about specific kernel
```

Menampilkan informasi detail tentang kernel tertentu termasuk status dan ketersediaannya.

<a id="advanced-cli-options"></a>
### 🔧 **Opsi Lanjutan CLI:**

<a id="json-output-for-scripting"></a>
#### **Output JSON (untuk scripting):**

```bash
sudo minios-kernel --json list
sudo minios-kernel --json status
sudo minios-kernel --json info
sudo minios-kernel --json package --repo linux-image-6.12.38+deb13-amd64 -o /tmp/output
sudo minios-kernel --json activate 6.12.38+deb13-amd64
sudo minios-kernel --json delete 6.12.38+deb13-amd64
```

<a id="advanced-package-options"></a>
#### **Opsi Paket Lanjutan:**

```bash
<a id="use-custom-temporary-directory-requires-at-least-1024mb-free-space"></a>
# Use custom temporary directory (requires at least 1024MB free space)
sudo minios-kernel package --repo linux-image-6.12.38+deb13-rt-amd64 -o /tmp/output --temp-dir /custom/temp

<a id="force-package-lists-update-if-outdated"></a>
# Force package lists update if outdated
sudo minios-kernel package --repo linux-image-6.12.38+deb13-rt-amd64 -o /tmp/output --force-update
```

<a id="help-and-usage"></a>
#### **Bantuan dan Penggunaan:**

```bash
minios-kernel --help                    # General help (doesn't require root)
sudo minios-kernel package --help       # Package command help
sudo minios-kernel list --help          # List command help
sudo minios-kernel activate --help      # Activate command help
sudo minios-kernel info --help          # Info command help
sudo minios-kernel status --help        # Status command help
sudo minios-kernel delete --help        # Delete command help
```

---

<a id="troubleshooting"></a>
## 🔧 Pemecahan Masalah

<a id="common-issues-and-solutions"></a>
### Masalah Umum dan Solusinya:

<a id="minios-directory-not-found"></a>
#### **🚫 Direktori MiniOS Tidak Ditemukan**

- **Penyebab:** Alat tidak dapat menemukan direktori MiniOS
- **Solusi:** Pastikan Anda menjalankan dari sistem MiniOS atau USB drive sudah ter-mount dengan benar
- **Cek:** Jalankan `sudo minios-kernel status` untuk memverifikasi deteksi direktori

<a id="permission-denied"></a>
#### **🔒 Izin Ditolak**

- **Penyebab:** Direktori MiniOS hanya-baca atau izin tidak cukup
- **Solusi:** Pastikan Anda memiliki hak administrator dan filesystem dapat ditulis
- **Cek:** Verifikasi status direktori MiniOS di GUI atau CLI

<a id="package-installation-failed"></a>
#### **📦 Instalasi Paket Gagal**

- **Penyebab:** File paket rusak, masalah jaringan, atau masalah dependensi
- **Solusi:** 
  - Verifikasi integritas file paket
  - Periksa koneksi jaringan untuk paket dari repositori
  - Perbarui daftar paket: `sudo apt update`

<a id="kernel-panic-after-activation"></a>
#### **💥 Kernel Panic Setelah Aktivasi**

- **Penyebab:** Kernel tidak kompatibel atau driver kurang
- **Solusi:** 
  - Boot dari mode rescue atau kernel lama
  - Gunakan `sudo minios-kernel activate <working-version>` untuk mengaktifkan kernel yang sudah terbukti berjalan
  - Periksa kompatibilitas kernel dengan perangkat keras Anda

<a id="system-boots-old-kernel"></a>
#### **🔄 Sistem Boot ke Kernel Lama**

- **Penyebab:** Konfigurasi bootloader tidak diperbarui dengan benar
- **Solusi:** 
  - Jalankan ulang aktivasi kernel: `sudo minios-kernel activate <version>`
  - Pastikan kernel sudah dipaketkan dan diinstal dengan benar

<a id="hardware-not-working-after-kernel-change"></a>
#### **⚠️ Perangkat Keras Tidak Berfungsi Setelah Ganti Kernel**

- **Penyebab:** Driver tidak ada di kernel baru
- **Solusi:**
  - Pastikan file modul kernel SquashFS sudah diinstal
  - Cek apakah kernel baru mendukung perangkat keras Anda
  - Pertimbangkan menggunakan varian kernel lain

<a id="kernel-recovery-from-original-minios-image"></a>
#### **🚨 Pemulihan Kernel dari MiniOS Image Asli**

Jika Anda perlu memulihkan dari kernel yang rusak atau tidak kompatibel, Anda bisa boot dari MiniOS ISO/USB asli:

```bash
<a id="boot-from-original-minios-image-with-from-parameter"></a>
# Boot from original MiniOS image with from= parameter
<a id="at-boot-prompt-specify-your-installed-minios-device"></a>
# At boot prompt, specify your installed MiniOS device
from=/dev/sda1  # Replace with your actual MiniOS device
```

**Proses Pemulihan:**
Saat Anda boot dari image ISO/USB MiniOS asli dan menentukan parameter `from=` pada perangkat tempat MiniOS terinstal, sistem init akan mendeteksi dan memungkinkan Anda mengakses sistem MiniOS yang terinstal. Metode pemulihan tergantung apakah file kernel asli masih tersedia:

1. **Jika kernel asli masih ada:** 
   - Boot berjalan lancar dengan kernel asli dari ISO/USB
   - Aktifkan kernel asli secara manual: `sudo minios-kernel activate <original-kernel-version>`

2. **Jika kernel asli sudah terhapus:** 
   - Salin file kernel dari image MiniOS asli dan pulihkan ke lokasi yang sesuai di instalasi MiniOS Anda
   - Aktifkan kernel yang dipulihkan secara manual: `sudo minios-kernel activate <original-kernel-version>`

Pada kedua kasus, aktivasi kernel memerlukan intervensi manual setelah proses pemulihan.

<a id="diagnostic-commands"></a>
### 🔍 **Perintah Diagnostik:**

**Cek Status Sistem Saat Ini:**
```bash
sudo minios-kernel status
sudo minios-kernel info     # Current active kernel info
uname -r                    # Current running kernel
cat /proc/version           # Kernel version details
lsmod                       # Loaded kernel modules
```

**Verifikasi File Kernel:**
```bash
ls -la /minios/kernels/     # List packaged kernels
ls -la /minios/boot/        # List boot files
```

**Cek Konfigurasi Bootloader:**
```bash
grep -r "vmlinuz" /minios/boot/  # Find kernel references in boot configs
```

---

<a id="file-structure-overview"></a>
## 📋 Ikhtisar Struktur File

MiniOS Kernel Manager secara otomatis mengelola file-file berikut:

<a id="kernel-repository-structure"></a>
### **Struktur Repository Kernel:**

```
/minios/
├── 01-kernel.sb                   # Active kernel module (standard location)
├── kernels/                       # Repository of inactive/alternative kernels
│   ├── 01-kernel-<version>.sb     # SquashFS kernel modules
│   ├── vmlinuz-<version>          # Kernel binaries
│   └── initrfs-<version>.img      # Initial RAM filesystems
├── boot/
│   ├── vmlinuz-<version>          # Active kernel binary
│   ├── initrfs-<version>.img      # Active initial RAM filesystem
│   ├── syslinux/
│   │   └── syslinux.cfg           # SYSLINUX bootloader config
│   └── grub/
│       └── grub.cfg               # GRUB bootloader config
```

**Catatan:** Modul standar `01-kernel.sb` yang disertakan dalam MiniOS berisi driver tambahan selain yang terdapat pada paket kernel repository asli. Driver tambahan ini memberikan kompatibilitas perangkat keras yang lebih baik untuk adaptor nirkabel dan perangkat penyimpanan.

<a id="status-indicators"></a>
### **Indikator Status:**

- **AKTIF:** Kernel yang dikonfigurasi di bootloader (akan digunakan saat restart berikutnya)
- **BERJALAN:** Kernel yang sedang dijalankan
- **TERSEDIA:** Sudah dikemas dan siap diaktifkan

<a id="automatic-operations"></a>
### **Operasi Otomatis:**

- ✅ Pengemasan dan kompresi kernel
- ✅ Pembuatan initramfs dengan driver yang sesuai
- ✅ Instalasi ke repository MiniOS
- ✅ Pembaruan konfigurasi bootloader
- ✅ Manajemen symlink untuk kernel aktif
- ✅ Pembersihan file sementara

---

<a id="best-practices"></a>
## 🎯 Praktik Terbaik

<a id="kernel-selection"></a>
### **Pemilihan Kernel:**

- Gunakan kernel dari repository resmi Debian/Ubuntu jika memungkinkan
- Uji kernel baru di lingkungan non-produksi terlebih dahulu
- Simpan minimal satu kernel yang sudah terbukti berfungsi untuk pemulihan

<a id="before-installing"></a>
### **Sebelum Instalasi:**

- Pastikan direktori MiniOS dapat ditulis
- Pastikan ruang disk cukup (ukuran kernel bisa 100-500MB)
- Perbarui daftar paket untuk kernel repository

<a id="after-installation"></a>
### **Setelah Instalasi:**

- Uji kernel baru secara menyeluruh
- Pastikan semua perangkat keras berfungsi dengan baik
- Simpan kernel sebelumnya sebagai cadangan sampai kernel baru terbukti stabil

<a id="recovery-planning"></a>
### **Perencanaan Pemulihan:**

- Selalu simpan cadangan kernel yang berfungsi
- Ketahui cara boot dari media rescue jika diperlukan
- Dokumentasikan kernel mana yang cocok dengan konfigurasi perangkat keras Anda
