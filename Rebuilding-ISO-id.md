<a id="rebuilding-iso"></a>
# Membangun Ulang ISO

Panduan ini menjelaskan cara membangun ulang dan menyesuaikan citra ISO MiniOS menggunakan alat bawaan. Baik Anda ingin membuat versi ringan, menambahkan perangkat lunak khusus, atau mendistribusikan sistem yang telah dikustomisasi, alat ini memudahkan Anda untuk mengemas ulang sistem live Anda menjadi ISO bootable baru.

<a id="overview"></a>
## Ikhtisar

MiniOS menyediakan alat yang kuat untuk membangun ulang citra ISO langsung dari sistem live yang sedang berjalan. Ini memungkinkan Anda untuk:

- **Menghapus perangkat lunak yang tidak diinginkan** untuk membuat distribusi yang lebih ringan
- **Menambahkan modul khusus** dengan perangkat lunak tambahan
- **Membuat versi khusus** untuk kebutuhan spesifik
- **Mendistribusikan sistem yang telah dikustomisasi** ke pengguna lain
- **Membuat media instalasi** dengan konfigurasi Anda saat ini

<a id="quick-start"></a>
## Mulai Cepat

Cara termudah untuk membuat ISO dari sistem Anda saat ini:

```bash
sudo sb2iso
```

Ini akan membuat `minios-YYYYMMDD_HHMM.iso` di direktori Anda saat ini dengan semua modul yang sedang dimuat.

<a id="main-tool-sb2iso"></a>
## Alat Utama: sb2iso

**sb2iso** adalah alat utama untuk membangun ulang citra ISO. Alat ini membaca sistem live Anda saat ini dan mengemasnya menjadi file ISO bootable.

<a id="basic-usage"></a>
### Penggunaan Dasar

```bash
<a id="create-iso-with-default-name"></a>
# Create ISO with default name
sudo sb2iso

<a id="create-iso-with-custom-name"></a>
# Create ISO with custom name
sudo sb2iso --name my_custom_minios.iso

<a id="create-iso-excluding-specific-modules"></a>
# Create ISO excluding specific modules
sudo sb2iso --exclude 'firefox|libreoffice' --name minios_lite.iso

<a id="add-extra-modules-to-the-iso"></a>
# Add extra modules to the ISO
sudo sb2iso extra_module.sb development_tools.sb --name minios_extended.iso
```

<a id="command-options"></a>
### Opsi Perintah

| Opsi | Deskripsi | Contoh |
|--------|-------------|---------|
| `-e, --exclude REGEX` | Mengecualikan file/modul yang sesuai pola | `--exclude 'firefox\|games'` |
| `-n, --name NAME` | Menentukan nama file keluaran | `--name minios_custom.iso` |
| `--menu TYPE` | Mengatur bahasa atau tipe menu | `--menu ru_RU` atau `--menu multilang` |
| `--help` | Menampilkan informasi bantuan | `--help` |
| `--version` | Menampilkan versi | `--version` |

<a id="supported-menu-types"></a>
### Tipe Menu yang Didukung

- **multilang** (default) - Menu multi-bahasa dengan pilihan bahasa
- **Kode bahasa** - Menu satu bahasa: `en_US`, `ru_RU`, `de_DE`, `es_ES`, `it_IT`, `id_ID`, `pt_BR`, `pt_PT`, `fr_FR`

<a id="practical-examples"></a>
## Contoh Praktis

<a id="creating-lightweight-versions"></a>
### Membuat Versi Ringan

**Hapus aplikasi berat:**
```bash
sudo sb2iso --exclude 'firefox|libreoffice|gimp|thunderbird' --name minios_light.iso
```

**Buat sistem hanya mode teks:**
```bash
sudo sb2iso --exclude 'desktop|xorg|apps|firefox' --name minios_minimal.iso
```

**Hapus aplikasi multimedia:**
```bash
sudo sb2iso --exclude 'vlc|audacity|multimedia' --name minios_office.iso
```

<a id="adding-custom-software"></a>
### Menambahkan Perangkat Lunak Khusus

**Tambahkan alat pengembangan:**
```bash
<a id="first-create-a-development-module-see-creating-modules-guide"></a>
# First create a development module (see Creating Modules guide)
apt2sb install -l 5 gcc g++ make git python3-dev -n 06-development.sb

<a id="then-include-it-in-the-iso"></a>
# Then include it in the ISO
sudo sb2iso 06-development.sb --name minios_dev.iso
```

**Tambahkan aplikasi game:**
```bash
<a id="create-and-add-a-games-module"></a>
# Create and add a games module
sudo sb2iso games.sb entertainment.sb --name minios_gaming.iso
```

<a id="language-specific-isos"></a>
### ISO Khusus Bahasa

**Buat ISO lokal Rusia:**
```bash
sudo sb2iso --menu ru_RU --name minios_ru.iso
```

**Buat ISO Jerman:**
```bash
sudo sb2iso --menu de_DE --name minios_de.iso
```

<a id="professionaleducational-distributions"></a>
### Distribusi Profesional/Pendidikan

**ISO edukasi dengan alat pembelajaran:**
```bash
sudo sb2iso educational_software.sb science_tools.sb --exclude 'games|entertainment' --name minios_education.iso
```

**ISO bisnis:**
```bash
sudo sb2iso office_suite.sb accounting_tools.sb --exclude 'games|multimedia' --name minios_business.iso
```

<a id="advanced-customization-workflow"></a>
## Alur Kustomisasi Lanjutan

<a id="1-prepare-your-system"></a>
### 1. Siapkan Sistem Anda

Mulai dengan sistem MiniOS yang bersih dan sesuaikan:

```bash
<a id="install-additional-software"></a>
# Install additional software
sudo apt update
sudo apt install your-packages

<a id="configure-settings"></a>
# Configure settings
<a id="edit-configuration-files"></a>
# Edit configuration files
<a id="set-up-user-preferences"></a>
# Set up user preferences
```

<a id="2-create-custom-modules"></a>
### 2. Buat Modul Khusus

Simpan perubahan Anda sebagai modul:

```bash
<a id="save-all-system-changes"></a>
# Save all system changes
sudo savechanges my_customizations.sb

<a id="or-create-specific-modules"></a>
# Or create specific modules
sudo apt2sb install package1 package2 -n 05-extra-tools.sb
```

<a id="3-test-your-modules"></a>
### 3. Uji Modul Anda

Sebelum membuat ISO final, uji modul Anda:

```bash
<a id="activate-module-to-test"></a>
# Activate module to test
sudo sb activate my_customizations.sb

<a id="test-functionality"></a>
# Test functionality
<a id="if-issues-found-deactivate-and-fix"></a>
# If issues found, deactivate and fix
sudo sb deactivate my_customizations.sb
```

<a id="4-create-final-iso"></a>
### 4. Buat ISO Final

```bash
<a id="create-iso-with-your-customizations"></a>
# Create ISO with your customizations
sudo sb2iso my_customizations.sb 05-extra-tools.sb --name my_distribution.iso
```

<a id="working-with-modules"></a>
## Bekerja dengan Modul

<a id="understanding-module-numbers"></a>
### Memahami Nomor Modul

Modul dimuat berdasarkan urutan angka:
- **00-core** - Sistem dasar (selalu disertakan)
- **01-kernel** - Kernel dan driver
- **02-firmware** - Firmware perangkat keras
- **03-gui-base** - Komponen GUI dasar
- **04-desktop** - Lingkungan desktop
- **05-apps** - Aplikasi
- **06+** - Modul tambahan

<a id="module-management-commands"></a>
### Perintah Manajemen Modul

```bash
<a id="list-active-modules"></a>
# List active modules
sudo sb list

<a id="examine-module-contents"></a>
# Examine module contents
sudo sb2dir module.sb
ls module.sb/
sudo rmsbdir module.sb

<a id="convert-directory-to-module"></a>
# Convert directory to module
sudo dir2sb my_directory/ my_module.sb

<a id="save-current-system-changes"></a>
# Save current system changes
sudo savechanges my_changes.sb
```

<a id="excluding-content-patterns"></a>
## Pengecualian Pola Konten

Opsi `--exclude` menggunakan regular expression untuk mencocokkan path file. Pola umum:

<a id="application-exclusions"></a>
### Pengecualian Aplikasi

```bash
<a id="web-browsers"></a>
# Web browsers
--exclude 'firefox|chromium|browser'

<a id="office-suites"></a>
# Office suites
--exclude 'libreoffice|office'

<a id="multimedia"></a>
# Multimedia
--exclude 'vlc|media|audio|video'

<a id="games"></a>
# Games
--exclude 'games|play'

<a id="development-tools"></a>
# Development tools
--exclude 'gcc|development|ide'
```

<a id="system-component-exclusions"></a>
### Pengecualian Komponen Sistem

```bash
<a id="gui-components"></a>
# GUI components
--exclude 'desktop|xorg|gui'

<a id="firmware"></a>
# Firmware
--exclude 'firmware'

<a id="documentation"></a>
# Documentation
--exclude 'doc|man|help'

<a id="language-packs"></a>
# Language packs
--exclude 'locale|lang'
```

<a id="combined-exclusions"></a>
### Pengecualian Gabungan

```bash
<a id="create-minimal-system"></a>
# Create minimal system
--exclude 'desktop|xorg|apps|firefox|firmware'

<a id="remove-multimedia-and-games"></a>
# Remove multimedia and games
--exclude 'multimedia|games|vlc|audio|video'

<a id="keep-only-core-and-basic-tools"></a>
# Keep only core and basic tools
--exclude 'firefox|libreoffice|games|multimedia|development'
```

<a id="system-requirements"></a>
## Persyaratan Sistem

<a id="running-sb2iso"></a>
### Menjalankan sb2iso

- **Sistem**: Harus dijalankan dari sistem live MiniOS
- **Hak Akses**: Membutuhkan akses root (`sudo`)
- **Memori**: RAM cukup untuk file sementara
- **Penyimpanan**: Ruang kosong untuk output ISO (biasanya 1-4 GB)

<a id="boot-files-requirement"></a>
### Persyaratan File Boot

**sb2iso** membutuhkan file boot tersedia. Jika Anda memuat sistem ke RAM, gunakan:

```bash
<a id="boot-with-full-ram-copy"></a>
# Boot with full RAM copy
toram=full
```

Atau pastikan file boot dapat diakses di media asli.

<a id="troubleshooting"></a>
## Pemecahan Masalah

<a id="common-issues"></a>
### Masalah Umum

**"Tidak dapat menemukan direktori sumber MiniOS"**
- Pastikan Anda menjalankan di sistem live MiniOS
- Periksa apakah file boot tersedia
- Coba gunakan parameter boot `toram=full`

**"File yang dibutuhkan tidak ditemukan"**
- File boot mungkin hilang
- Pastikan Anda menggunakan sistem MiniOS yang lengkap

**Pembuatan ISO gagal**
- Periksa ruang disk yang tersedia
- Pastikan Anda memiliki izin menulis
- Pastikan tidak ada file yang digunakan selama pembuatan

**Modul tidak disertakan**
- Periksa file modul ada dan dapat dibaca
- Pastikan format modul (.sb files)
- Pastikan ruang cukup untuk semua modul

<a id="debug-information"></a>
### Informasi Debug

Aktifkan output verbose untuk pemecahan masalah:

```bash
<a id="check-system-status"></a>
# Check system status
sudo sb list
df -h
ls -la /run/initramfs/memory/

<a id="test-module-loading"></a>
# Test module loading
sudo sb activate test_module.sb
sudo sb deactivate test_module.sb
```

<a id="best-practices"></a>
## Praktik Terbaik

<a id="planning-your-iso"></a>
### Merencanakan ISO Anda

1. **Mulai Bersih**: Mulai dengan sistem MiniOS yang baru
2. **Uji Secara Menyeluruh**: Validasi semua kustomisasi sebelum membuat ISO
3. **Dokumentasikan Perubahan**: Catat semua modifikasi yang dilakukan
4. **Pertimbangan Ukuran**: Pantau ukuran ISO untuk kebutuhan distribusi

<a id="module-organization"></a>
### Organisasi Modul

1. **Pengelompokan Logis**: Kelompokkan perangkat lunak terkait dalam modul
2. **Penomoran yang Tepat**: Gunakan nomor modul yang sesuai
3. **Pengujian**: Uji setiap modul secara terpisah
4. **Dependensi**: Pahami dependensi antar modul

<a id="distribution-preparation"></a>
### Persiapan Distribusi

1. **Konvensi Penamaan**: Gunakan nama ISO yang deskriptif
2. **Dokumentasi**: Sertakan petunjuk penggunaan
3. **Dukungan Bahasa**: Pertimbangkan pengguna internasional
4. **Optimasi Ukuran**: Hapus komponen yang tidak diperlukan

<a id="integration-with-other-tools"></a>
## Integrasi dengan Alat Lain

<a id="creating-custom-modules"></a>
### Membuat Modul Khusus

Sebelum membangun ulang ISO, Anda dapat membuat modul khusus:

- **apt2sb** - Membuat modul dari instalasi paket
- **script2sb** - Membuat modul menggunakan skrip khusus
- **chroot2sb** - Membuat modul secara interaktif
- **savechanges** - Menyimpan modifikasi sistem saat ini

Lihat panduan [Membuat Modul](Creating-Modules-id) untuk instruksi detail.

<a id="building-from-source"></a>
### Membangun dari Sumber

Untuk kustomisasi penuh, pertimbangkan membangun dari source:

- **minios-live** - Membangun sistem lengkap dari awal
- **minios-cmd** - Antarmuka build yang disederhanakan

Lihat panduan [Membangun MiniOS](Building-MiniOS-id) untuk build dari source.

<a id="conclusion"></a>
## Kesimpulan

Alat membangun ulang ISO di MiniOS menyediakan cara yang kuat untuk menyesuaikan dan mendistribusikan ulang sistem Linux. Baik Anda membuat distribusi khusus, menghapus perangkat lunak yang tidak diinginkan, atau menambahkan fungsionalitas khusus, alat ini memudahkan Anda mengemas sistem live menjadi citra ISO profesional.

Mulailah dengan kustomisasi sederhana dan secara bertahap beralih ke distribusi yang lebih kompleks seiring Anda semakin memahami sistem modul dan opsi yang tersedia.
