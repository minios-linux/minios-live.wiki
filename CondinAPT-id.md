<a id="condinapt-a-comprehensive-guide-to-conditional-package-installation"></a>
# CondinAPT: Panduan Lengkap Instalasi Paket Bersyarat

**CondinAPT** adalah alat serbaguna untuk mengotomatisasi instalasi paket di sistem berbasis Debian (Debian, Ubuntu, dan turunannya). Fitur utamanya adalah kemampuan untuk mendefinisikan kondisi dan aturan kompleks untuk instalasi setiap paket berdasarkan konfigurasi sistem apa pun.

**Area Penerapan:**
- Sistem build distribusi Linux
- Otomatisasi setup server dan workstation
- Deploy berbagai konfigurasi sistem
- Manajemen paket di container Docker
- Pipeline CI/CD untuk setup environment
- Pembuatan image instalasi kustom

<a id="table-of-contents"></a>
## Daftar Isi

<a id="fundamentals"></a>
### Dasar-dasar

- [Cara Kerja dan Komponen Inti](#how-it-works-and-core-components)
- [Mulai Cepat](#quick-start)
- [Penggunaan](#usage)

<a id="syntax-and-capabilities"></a>
### Sintaks dan Kapabilitas

- [Sintaks File Daftar Paket](#package-list-file-syntax)
- [Filter dan Kondisi](#filters-and-conditions)
- [Antrian Instalasi](#installation-queues)
- [Antrian Prioritas](#priority-queue)

<a id="operating-modes"></a>
### Mode Operasi

- [Mode Operasi dan Debugging](#operating-modes-and-debugging)
- [Penanganan Error dan Pemulihan](#error-handling-and-recovery)

<a id="advanced-usage"></a>
### Penggunaan Lanjutan

- [Fitur Lanjutan](#advanced-features)
- [Integrasi dengan Sistem Build](#integration-with-build-systems)

<a id="practical-examples"></a>
### Contoh Praktis

- [Contoh Skenario Dunia Nyata](#examples-of-real-world-scenarios)
- [Tips Optimasi](#optimization-tips)
- [Pemecahan Masalah](#troubleshooting)

**Fitur Utama:**

*   **Instalasi Bersyarat:** Instal paket berdasarkan filter yang fleksibel (+, -).
*   **Konfigurasi Eksternal:** Pemisahan total antara logika (daftar paket) dan data (parameter sistem).
*   **Antrean Instalasi:** Membagi proses menjadi beberapa tahap berurutan untuk menyelesaikan dependensi.
*   **Antrean Prioritas:** Menjamin instalasi paket penting terlebih dahulu.
*   **Logika Kompleks:** Mendukung operator "AND" (`&&`), "OR" (`||`), serta filter grup (`+{a|b}`, `-{a&b}`).
*   **Keterbacaan:** Mendukung komentar dan baris kosong untuk menata daftar.
*   **Kompatibilitas Mundur:** Mendukung daftar paket sederhana tanpa syarat.

<a id="how-it-works-and-core-components"></a>
## Cara Kerja dan Komponen Inti

CondinAPT beroperasi dengan empat berkas utama:

1.  **Script `condinapt`:** Inti utama, berisi seluruh logika pemrosesan.

2.  **Berkas konfigurasi utama (`-c`):** Berkas yang berisi variabel bash yang mendeskripsikan lingkungan saat ini.

    Contoh (`system.conf`):

    ```bash
    DISTRIBUTION="bookworm"
    SYSTEM_TYPE="server"
    ENVIRONMENT="production"
    LOCALE="en_US"
    FEATURES="web,database"
    ```

3.  **Berkas pemetaan filter (`-m`):** Menghubungkan prefix pendek (yang digunakan dalam daftar paket) ke nama variabel dari berkas konfigurasi utama. Berkas ini **opsional**. Jika filter tidak ada di berkas pemetaan filter, maka akan digunakan sebagai nama variabel dari berkas konfigurasi utama. Jika variabel tidak ditemukan, CondinAPT akan mendeklarasikannya kosong.

    Contoh (`filters.map`):

    ```text
    d=DISTRIBUTION
    st=SYSTEM_TYPE
    env=ENVIRONMENT
    arch=ARCHITECTURE
    feat=FEATURES
    ```

4.  **Berkas daftar paket (`-l`):** Berkas utama yang mendeskripsikan apa saja yang akan diinstal dan dalam kondisi apa.

<a id="quick-start"></a>
## Mulai Cepat

Untuk mengenal CondinAPT dengan cepat, buat contoh sederhana berikut:

**1. Buat berkas konfigurasi `config.conf`:**
```bash
<a id="basic-system-parameters"></a>
# Basic system parameters
DISTRIBUTION="bookworm"
SYSTEM_TYPE="server"
ENVIRONMENT="production"
```

**2. Buat daftar paket `packages.list`:**
```text
<a id="base-packages---always-installed"></a>
# Base packages - always installed
vim
curl

<a id="packages-only-for-servers"></a>
# Packages only for servers
nginx +SYSTEM_TYPE=server
mysql-server +SYSTEM_TYPE=server

<a id="exclude-packages-for-production-environment"></a>
# Exclude packages for production environment
debug-tools -ENVIRONMENT=production
```

**3. Jalankan instalasi:**
```bash
bash
./condinapt -l packages.list -c config.conf
```

**4. Atau uji dengan mode simulasi:**
```bash
bash
./condinapt -l packages.list -c config.conf -s
```

<a id="usage"></a>
## Penggunaan

<a id="command-line"></a>
### Baris Perintah

```bash
./condinapt [OPTIONS]
```

| Flag         | Long Flag                      | Argumen  | Deskripsi                                           |
| :----------- | :----------------------------- | :------- | :-------------------------------------------------- |
| `-l`         | `--package-list`               | `PATH`   | **(Wajib)** Path ke berkas daftar paket.            |
| `-c`         | `--config`                     | `PATH`   | **(Wajib)** Path ke berkas konfigurasi utama.       |
| `-m`         | `--filter-mapping`             | `PATH`   | (Opsional) Path ke berkas pemetaan filter.          |
| `-P`         | `--priority-list`              | `PATH`   | (Opsional) Path ke berkas filter prioritas. Berkas berisi pola regex untuk mencocokkan paket. Paket yang cocok akan dipindahkan ke antrian prioritas (dengan filter tetap dipertahankan). |
| `-s`         | `--simulation`                 |          | Mode simulasi. Paket tidak akan diinstal.           |
| `-C`         | `--check-only`                 |          | Hanya memeriksa apakah paket sudah terinstal. Mengembalikan exit code 1 jika ada paket yang belum terinstal. Di akhir, menampilkan perintah untuk menginstal paket yang belum ada. |
| `-v` / `-vv` | `--verbose` / `--very-verbose` |          | Output verbose / sangat verbose.                    |
| `-x`         | `--xtrace`                     |          | Aktifkan pelacakan perintah `set -x`.               |
| `-f`         | `--force`                      |          | Paksa pembaruan daftar paket sebelum instalasi. Secara default, update dilewati jika `/var/cache/apt/pkgcache.bin` ada. |
| `-h`         | `--help`                       |          | Tampilkan bantuan.                                  |

<a id="package-list-file-syntax"></a>
## Sintaks Berkas Daftar Paket

<a id="basic-structure"></a>
### Struktur Dasar

Ini adalah inti dari CondinAPT. Seluruh logika dideskripsikan di sini.

Setiap baris dalam berkas daftar paket terdiri dari dua bagian utama:

1. **Nama paket dengan spesifikasi versi dan rilis (opsional)**
2. **Filter kondisi** - mendefinisikan kondisi di mana paket akan diinstal

> **Dasar untuk semua contoh di bawah:**
> Untuk semua contoh berikut, diasumsikan bahwa berkas `system.conf` dan `filters.map` dari bagian [Cara Kerja dan Komponen Inti](#how-it-works-and-core-components) digunakan.
>
> *   `DISTRIBUTION` = `"bookworm"`
> *   `SYSTEM_TYPE` = `"server"`
> *   `ENVIRONMENT` = `"production"`

<a id="package-name-structure"></a>
### Struktur Nama Paket

**Nama sederhana:**
```
vim
```

**Versi paket:**
- `package=version` — syarat versi longgar. Jika versi yang diminta tidak tersedia, akan diinstal versi yang tersedia.
  ```
  git=2.25.1
  ```
- `package==version` — syarat ketat. Jika versi tidak ditemukan, instalasi dibatalkan dengan error.
  ```
  curl==7.68.0
  ```

**Spesifikasi rilis:**
Rilis ditentukan menggunakan simbol `@`, yang memungkinkan mengaitkan instalasi ke branch repository tertentu.
```
telegram@bookworm-backports
kernel-image-6.5.0@trixie-backports
```

<a id="file-structure"></a>
### Struktur Berkas

*   **Nama paket:** Setiap paket atau kondisi ditulis pada baris baru.
*   **Komentar:** Baris yang diawali dengan `#`, atau teks setelah `#` pada baris, sepenuhnya diabaikan.
*   **Baris kosong:** Diabaikan dan hanya untuk pemisah visual.

```bash
#=== Multimedia ===
vlc          # Excellent media player
audacious    # Another media player

#=== Graphics ===
gimp
```

<a id="filters-and-conditions"></a>
## Filter dan Kondisi

Filter memungkinkan Anda menetapkan kondisi tambahan untuk pemilihan paket. Filter membandingkan nilai variabel sistem (arsitektur, distribusi, lingkungan kerja) dengan yang ditentukan dalam berkas konfigurasi.

<a id="single-filters"></a>
#### Filter Tunggal

*   **`+` (Positif):** Kondisi bernilai benar jika nilai variabel **sesuai**.
    **Format:** `+<prefix>=<value>`
    
    *   **Baris:** `nginx +st=server`
    *   **Analisis:** `SYSTEM_TYPE` sama dengan `"server"`. Kondisi benar.
    *   **Hasil:** `nginx` akan diinstal.

*   **Beberapa filter positif dengan prefix sama:**
    Bertindak sebagai kondisi OR.
    **Format:** `+<prefix>=<value1> +<prefix>=<value2>`
    
    *   **Baris:** `debug-tools +env=development +env=testing`
    *   **Analisis:** `ENVIRONMENT` sama dengan `"production"`, tidak sesuai dengan `"development"` maupun `"testing"`. Kondisi salah.
    *   **Hasil:** `debug-tools` tidak akan diinstal.

*   **`-` (Negatif):** Kondisi bernilai benar jika nilai variabel **tidak sesuai**.
    **Format:** `-<prefix>=<value>`

    *   **Baris:** `monitoring-tools -st=desktop`
    *   **Analisis:** `SYSTEM_TYPE` sama dengan `"server"`, tidak sama dengan `"desktop"`. Kondisi benar.
    *   **Hasil:** `monitoring-tools` akan diinstal.

*   **Beberapa filter negatif:**
    Paket dikecualikan jika ADA kondisi yang cocok.
    **Format:** `-<prefix>=<value1> -<prefix>=<value2>`
    
    *   **Baris:** `realtek-driver -d=trixie -d=sid`
    *   **Analisis:** `DISTRIBUTION` sama dengan `"bookworm"`, tidak sama dengan `"trixie"` maupun `"sid"`. Kondisi pengecualian tidak terpenuhi.
    *   **Hasil:** `realtek-driver` akan diinstal.

<a id="group-filters"></a>
#### Filter Grup

*   **`+{a|b}` (OR untuk inklusi):** Bernilai benar jika **setidaknya satu** kondisi dalam grup bernilai benar.

    *   **Baris:** `web-server +{st=server|st=web-server}`
    *   **Analisis:** `SYSTEM_TYPE` sama dengan `"server"`. Kondisi pertama benar, sudah cukup.
    *   **Hasil:** Paket akan diinstal.

*   **`+{a&b}` (AND untuk inklusi):** Bernilai benar hanya jika **semua** kondisi dalam grup bernilai benar.

    *   **Baris:** `database-tools +{d=bookworm&st=server}`
    *   **Analisis:** `DISTRIBUTION` sama dengan `"bookworm"` (benar) DAN `SYSTEM_TYPE` sama dengan `"server"` (benar).
    *   **Hasil:** Paket akan diinstal.

*   **`-{a|b}` (OR untuk pengecualian):** Paket dikecualikan jika **setidaknya satu** kondisi bernilai benar.

    *   **Baris:** `debug-tools -{env=production|st=minimal}`
    *   **Analisis:** `ENVIRONMENT` sama dengan `"production"`. Kondisi pertama benar, jadi paket dikecualikan.
    *   **Hasil:** Paket tidak akan diinstal.

*   **`-{a&b}` (AND untuk pengecualian):** Paket dikecualikan hanya jika **semua** kondisi bernilai benar.

    *   **Baris:** `development-tools -{env=production&st=minimal}`
    *   **Analisis:** `ENVIRONMENT` sama dengan `"production"` (benar), tapi `SYSTEM_TYPE` tidak sama dengan `"minimal"`. Kondisi kedua salah. Grup tidak memicu pengecualian.
    *   **Hasil:** Paket akan diinstal (jika tidak ada filter lain).

<a id="alternatives"></a>
### Alternatif

Paket berbeda dapat ditawarkan untuk fungsi yang sama dan diinstal tergantung pada kondisi. Opsi alternatif dipisahkan dengan operator `||`.

**Penting:** Setiap alternatif harus memuat deskripsi lengkap — nama paket (dengan versi dan rilis opsional) dan sekumpulan filter.

**Contoh:**
```
postgresql +st=database-server || mysql-server +st=web-server
```
- Jika `SYSTEM_TYPE` adalah `database-server`, **postgresql** dipilih.
- Jika `SYSTEM_TYPE` adalah `web-server`, **mysql-server** diinstal.

<a id="logical-operators-for-packages"></a>
### Operator Logika untuk Paket

*   **`||` (OR / Fallback):** Coba instal bagian kiri. Jika gagal (paket tidak ditemukan atau terfilter), coba bagian kanan.

    *   **Baris:** `exfatprogs -d=bookworm || exfat-utils`
    *   **Analisis:** `DISTRIBUTION` tidak sama dengan `"bookworm"`, bagian kiri terfilter. CondinAPT lanjut ke bagian kanan. `exfat-utils` tidak punya filter, jadi akan diinstal.
    *   **Hasil:** `exfat-utils` akan diinstal.

*   **`&&` (AND / Konjungsi):** Semua bagian harus lolos pengecekan filter untuk masuk ke antrian.

    *   **Baris:** `nginx +st=web-server && php-fpm`
    *   **Analisis:** `SYSTEM_TYPE` sama dengan `"server"`, tapi kondisi butuh `"web-server"`. Bagian kiri gagal.
    *   **Hasil:** Tidak ada paket yang diinstal.

    *   **Contoh kompleks:** `monitoring-tools +env=production && prometheus +env=production && grafana +env=production`
    *   **Hasil:** Ketiga paket hanya akan diinstal jika `ENVIRONMENT` adalah `production`.

<a id="special-modifiers"></a>
### Modifier Khusus

*   **`!` (Paket Wajib):** Jika paket ditandai dengan `!`, tapi tidak ditemukan di repository, CondinAPT akan membatalkan eksekusi dengan error.

    *   **Baris:** `!essential-package`

*   **`@` (Spesifikasi Rilis):** Instal paket dari rilis Debian/Ubuntu tertentu (misal, `bookworm-backports`).

    *   **Baris:** `kernel-image-6.5.0 @trixie-backports`

<a id="package-version-specification"></a>
### Spesifikasi Versi Paket

CondinAPT memungkinkan kontrol versi paket yang diinstal secara presisi.

*   **Sintaks:**
    *   `package=VERSION`: Mencoba menginstal versi (`VERSION`) yang ditentukan. Jika tidak tersedia di repository, CondinAPT akan menginstal versi apa pun yang tersedia.
        *   Contoh: `my-app=1.2.3` (mencoba instal 1.2.3, jika tidak, misal, 1.2.4)
    *   `package==VERSION`: Instalasi **ketat** versi tertentu. Jika versi ini tidak tersedia di repository, paket **tidak akan diinstal**. Jika juga ditandai wajib (`!`), script akan keluar dengan error.
        *   Contoh: `another-app==2.0.0` (hanya instal 2.0.0, jika tidak, dilewati atau error jika wajib)

*   **Perilaku:**
    1.  CondinAPT pertama-tama memeriksa apakah versi paket yang diminta sudah terinstal di sistem. Jika ya, paket dianggap sudah terinstal dan dilewati.
    2.  Lalu memeriksa apakah versi yang diminta tersedia di repository (`apt-cache madison`).
    3.  **Jika menggunakan `=` (versi longgar):**
        *   Jika versi yang diminta tidak tersedia, CondinAPT akan memberi peringatan bahwa versi persis tidak ditemukan.
        *   Namun, akan tetap mencoba menginstal versi apa pun yang tersedia dari repository.
    4.  **Jika menggunakan `==` (versi ketat):**
        *   Jika versi yang diminta tidak tersedia, CondinAPT **tidak akan** menginstal paket.
        *   Jika paket ditandai wajib (`!`), script akan membatalkan eksekusi dengan error.
    5.  **Penahanan versi (`apt-mark hold`):**
        *   Jika paket berhasil diinstal dengan **versi yang persis diminta** (misal, jika `package==VERSION` berhasil, atau `package=VERSION` menemukan versi yang sama persis dan menginstalnya), CondinAPT akan otomatis menjalankan perintah `apt-mark hold` untuk paket tersebut.
        *   Ini mencegah update otomatis paket ke versi baru saat menjalankan `apt upgrade` berikutnya.

<a id="complex-filter-examples"></a>
### Contoh Filter Kompleks

<a id="example-1-complex-filters-for-a-single-package"></a>
#### Contoh 1: Filter kompleks untuk satu paket

**Tugas:** Instal `database-tools` untuk distribusi `bookworm`, tapi hanya jika tipe sistem adalah `server` atau `database-server`, dan bukan untuk environment `minimal`.

**`packages.list`:**

```bash
database-tools +d=bookworm +{st=server|st=database-server} -env=minimal
```

**Analisis (dengan konfigurasi kita):**

1.  `+d=bookworm`: Benar.
2.  `+{st=server|st=database-server}`: Benar, karena `SYSTEM_TYPE` adalah `"server"`.
3.  `-env=minimal`: Benar, karena `ENVIRONMENT` adalah `"production"`.
    **Hasil:** Semua kondisi benar. Paket akan diinstal.

<a id="example-2-fallback-chain-with-different-conditions"></a>
#### Contoh 2: Rantai fallback dengan kondisi berbeda

**Tugas:** Untuk Debian `trixie`, instal `firefox-esr`. Untuk `bookworm`, instal `firefox`. Untuk kasus lain, instal `w3m`.

**`packages.list`:**

```bash
firefox-esr +d=trixie || firefox +d=bookworm || w3m
```

**Analisis:**

1.  `firefox-esr +d=trixie`: Bagian kiri. `DISTRIBUTION` adalah `"bookworm"`, kondisi salah.
2.  `firefox +d=bookworm`: Bagian tengah. `DISTRIBUTION` adalah `"bookworm"`, kondisi benar.
3.  Karena bagian kedua dari rantai `||` berhasil, bagian ketiga (`w3m`) akan diabaikan.
    **Hasil:** `firefox` akan diinstal.

<a id="example-3-interaction-of-priority-queue-and-mandatory-package"></a>
#### Contoh 3: Interaksi antara antrian prioritas dan paket wajib

**Tugas:** `dkms` sangat penting untuk pembuatan modul; harus diinstal pertama. Di daftar utama, ditandai wajib, tapi dengan kondisi.

*   **`priority.list`:**

    ```text
^dkms$
^build-essential$
```

*   **`packages.list`:**

    ```text
!dkms +pv=standard # Mandatory, but with a condition
vim
```

**Analisis:**

1.  CondinAPT membaca pola prioritas `^dkms$` dan `^build-essential$`.
2.  Baris `!dkms +pv=standard` cocok dengan pola `^dkms$` dan dipindahkan ke antrian prioritas **dengan seluruh propertinya**: flag wajib (`!`) dan filter (`+pv=standard`).
3.  **Rencana Eksekusi:**

    *   **Antrian Prioritas:** Instal `!dkms +pv=standard` (flag wajib dan filter tetap dipertahankan).
    *   **Antrian Normal:** `vim`.

**Hasil:** `dkms` akan diinstal lebih dulu, tetapi filter `+pv=standard` tetap dievaluasi. Jika kondisi filter tidak terpenuhi, instalasi gagal karena flag `!` (wajib).

<a id="installation-queues"></a>
## Antrian Instalasi

Pemisah `---` pada baris terpisah membagi daftar menjadi grup (antrian). Paket dari satu antrian diinstal bersama dalam satu pemanggilan `apt`. Antrian dieksekusi secara berurutan.

<a id="normal-queues"></a>
### Antrian Normal

**Contoh:**

```text
<a id="queue-1-base-system"></a>
# Queue 1: Base system
systemd
network-manager
---
<a id="queue-2-web-server"></a>
# Queue 2: Web server
nginx
php-fpm
---
<a id="queue-3-monitoring"></a>
# Queue 3: Monitoring
prometheus
```

<a id="target-queues-with-release-specification"></a>
### Antrian Target (dengan spesifikasi rilis)

Paket dengan `@release` otomatis dikelompokkan ke antrian terpisah per rilis:

```text
<a id="regular-packages"></a>
# Regular packages
vim
git
---
<a id="packages-from-backports-create-a-separate-queue"></a>
# Packages from backports (create a separate queue)
linux-image-amd64 @bookworm-backports
nvidia-driver @bookworm-backports
```

<a id="priority-queue"></a>
## Antrian Prioritas

Mekanisme ini untuk instalasi prioritas paket-paket penting sambil mempertahankan filter dan kondisinya.

*   **Prinsip:** Berkas yang ditentukan dengan flag `-P` berisi pola regex (satu pola per baris, tanpa filter). CondinAPT memindai semua antrian, menemukan paket yang cocok dengan pola ini, dan memindahkannya (dengan seluruh filter dan kondisinya) ke "Antrian Prioritas" khusus yang dijalankan pertama.
*   **Pencocokan Pola:** Menggunakan pencocokan regex bash (`=~` operator). Pola bisa berupa nama paket sederhana atau ekspresi regex kompleks.
*   **Menjaga Konteks:** Berbeda dengan daftar prioritas sederhana, mekanisme ini menjaga seluruh kondisi paket, filter, dan spesifikasi rilis dari daftar paket asli.
*   **Override:** Paket yang cocok otomatis dihapus dari antrian asalnya (baik antrian reguler maupun target dengan `@release`) dan dipindahkan ke antrian prioritas. Target rilis tetap dipertahankan dalam antrian prioritas target terpisah.

**Contoh 1: Pencocokan nama paket sederhana**

*   **`packages.list`:**

    ```text
git +st=full-server   # Will only be installed for full servers
gpg -st=minimal       # Will be installed in all types except minimal
curl                  # Always installed
wget +d=trixie        # Only for trixie
vim +env=development  # Only for development environment
```

*   **`priority.list`:**

    ```text
^gpg$
^git$
```

*   **Analisis:**

    1.  CondinAPT membaca `priority.list` dan tahu bahwa paket yang cocok dengan pola `^gpg$` dan `^git$` harus diinstal lebih dulu.
    2.  Ia memindai `packages.list` dan menemukan baris `git +st=full-server`. Karena `git` cocok dengan pola, seluruh baris ini (dengan filter `+st=full-server`) dipindahkan ke antrian prioritas.
    3.  Begitu juga, `gpg -st=minimal` dipindahkan ke antrian prioritas dengan filter `-st=minimal` tetap dipertahankan.
    4.  **Rencana Akhir:**

        *   **Antrian Prioritas:** Instal `git +st=full-server` dan `gpg -st=minimal` (filter tetap dipertahankan dan dievaluasi).
        *   **Antrian Normal:** `curl`, `wget +d=trixie`, `vim +env=development`.

**Contoh 2: Pencocokan pola regex**

*   **`packages.list`:**

    ```text
linux-image-6.1.0-amd64 +arch=amd64
linux-headers-6.1.0-amd64 +arch=amd64
firmware-linux
build-essential
nginx +st=server
```

*   **`priority.list`:**

    ```text
^linux-.*
^firmware-.*
```

*   **Analisis:**

    1.  Pola `^linux-.*` cocok dengan `linux-image-6.1.0-amd64` dan `linux-headers-6.1.0-amd64`.
    2.  Pola `^firmware-.*` cocok dengan `firmware-linux`.
    3.  **Rencana Akhir:**

        *   **Antrian Prioritas:** `linux-image-6.1.0-amd64 +arch=amd64`, `linux-headers-6.1.0-amd64 +arch=amd64`, `firmware-linux`.
        *   **Antrian Normal:** `build-essential`, `nginx +st=server`.

<a id="operating-modes-and-debugging"></a>
## Mode Operasi dan Debugging

<a id="simulation-mode--s"></a>
#### Mode Simulasi (`-s`)

Memungkinkan Anda melihat paket apa saja yang akan diinstal tanpa benar-benar menginstalnya:

```bash
./condinapt -l packages.list -c system.conf -s
```

**Contoh Output:**
```text
I: Installation Queue #1:
I: Simulation mode ON. These packages would be installed: firefox-esr vlc htop
I: Simulation mode ON. No installation will be performed.
```

**Catatan:** Pada mode simulasi, script keluar dengan exit code 1.

<a id="check-mode--c"></a>
#### Mode Cek (`-C`)

Memeriksa paket mana dari daftar yang sudah terinstal di sistem:

```bash
./condinapt -l packages.list -c system.conf -C
```

**Perilaku:**
- Menampilkan error untuk paket yang belum terinstal
- Mengembalikan exit code 1 jika ada paket yang belum terinstal
- Di akhir, menampilkan perintah untuk menginstal paket yang belum ada

<a id="debugging-modes"></a>
#### Mode Debugging

**Output Verbose (`-v`):**
- Menampilkan informasi detail tentang pengecekan filter
- Menampilkan hasil untuk setiap paket

**Output Sangat Verbose (`-vv`):**
- Detail proses maksimum
- Menampilkan semua langkah antara

**Pelacakan Perintah (`-x`):**
- Mengaktifkan `set -x` untuk debugging script
- Menampilkan setiap perintah yang dijalankan

**Contoh dengan Debugging:**
```bash
./condinapt -l packages.list -c system.conf -vv -x
```

<a id="force-cache-update--f"></a>
#### Paksa Update Cache (`-f`)

Memaksa CondinAPT menjalankan `apt update` sebelum instalasi:

```bash
./condinapt -l packages.list -c system.conf -f
```

<a id="advanced-features"></a>
## Fitur Lanjutan

<a id="array-support-in-configuration"></a>
### Dukungan Array pada Konfigurasi

CondinAPT dapat bekerja dengan variabel array di berkas konfigurasi:

**`system.conf`:**
```bash
SUPPORTED_ARCHITECTURES=("amd64" "i386" "arm64")
AVAILABLE_ENVIRONMENTS=("production" "staging" "development")
```

**`filters.map`:**
```text
arch=SUPPORTED_ARCHITECTURES
env=AVAILABLE_ENVIRONMENTS
```

**`packages.list`:**
```text
<a id="install-for-any-supported-architecture"></a>
# Install for any supported architecture
multilib-support +arch=amd64
<a id="install-for-any-available-environment"></a>
# Install for any available environment
monitoring-tools +env=production
```

<a id="special-packages"></a>
### Paket Khusus

CondinAPT memiliki dukungan bawaan untuk paket-paket khusus yang membutuhkan penanganan spesial:

**Paket Virtual:**
- `qemu-kvm` - diperlakukan sebagai paket virtual

**Mekanisme Penanganan:**
1. CondinAPT memeriksa apakah paket virtual menggunakan perintah `apt-cache show`
2. Jika paket ditandai sebagai "murni virtual", dianggap tersedia untuk instalasi
3. Daftar paket khusus didefinisikan dalam array `SPECIAL_PACKAGES` di dalam script:
   ```bash
   SPECIAL_PACKAGES=("qemu-kvm")
   ```

**Menambah Daftar:** Untuk menambah paket khusus baru, Anda perlu mengedit array `SPECIAL_PACKAGES` di kode CondinAPT.

<a id="error-handling-and-recovery"></a>
## Penanganan Error dan Pemulihan

<a id="mandatory-packages"></a>
### Paket Wajib (`!`)

Jika paket ditandai sebagai wajib tapi tidak ditemukan di repository, CondinAPT akan:
1. Menampilkan pesan error
2. Membatalkan eksekusi (kecuali pada mode simulasi)
3. Mengembalikan exit code 1

**Contoh:**
```text
!essential-package +pv=standard
```

Jika `essential-package` tidak ditemukan di repository, eksekusi akan dibatalkan.

<a id="handling-unavailable-versions"></a>
### Penanganan Versi Tidak Tersedia

**Versi Longgar (`=`):**
- Jika versi persis tidak tersedia, akan diinstal versi apa pun yang tersedia
- Peringatan akan muncul tentang ketidaktersediaan versi yang diminta

**Versi Ketat (`==`):**
- Jika versi persis tidak tersedia, paket dilewati
- Jika paket wajib (`!`), eksekusi dibatalkan

<a id="version-holding-apt-mark-hold"></a>
### Penahanan Versi (`apt-mark hold`)

CondinAPT otomatis menahan versi paket pada kasus berikut:
- Ketika versi yang diminta persis berhasil diinstal
- Untuk paket dengan `==VERSION`, jika versi ditemukan dan diinstal
- Untuk paket dengan `=VERSION`, jika versi yang sama persis ditemukan dan diinstal

<a id="integration-with-build-systems"></a>
## Integrasi dengan Sistem Build

<a id="usage-in-automation-scripts"></a>
### Penggunaan dalam Script Otomasi

CondinAPT mudah diintegrasikan ke sistem build dan script otomasi. Untuk detail lebih lanjut tentang sintaks berkas paket, lihat bagian [Sintaks Berkas Daftar Paket](#package-list-file-syntax).

<a id="general-integration-example"></a>
### Contoh Integrasi Umum:

**Dalam script otomasi (`install.sh`):**
```bash
#!/bin/bash
set -e

<a id="define-base-paths"></a>
# Define base paths
SCRIPT_DIR="$(dirname "$(readlink -f "$0")")"
CONFIG_DIR="${SCRIPT_DIR}/config"

<a id="install-packages-via-condinapt"></a>
# Install packages via CondinAPT
./condinapt \
    -l "${SCRIPT_DIR}/packages.list" \
    -c "${CONFIG_DIR}/system.conf" \
    -m "${CONFIG_DIR}/filters.map"
```

<a id="universal-configuration-examples"></a>
### Contoh Konfigurasi Universal

**Contoh berkas pemetaan filter (`filters.map`):**
```text
<a id="basic-system-parameters-1"></a>
# Basic system parameters
d=DISTRIBUTION
arch=ARCHITECTURE
st=SYSTEM_TYPE
env=ENVIRONMENT

<a id="additional-features"></a>
# Additional features
feat=FEATURES
locale=LOCALE
version=VERSION
```

**Contoh konfigurasi (`system.conf`):**
```bash
<a id="basic-parameters"></a>
# Basic parameters
DISTRIBUTION="bookworm"
ARCHITECTURE="amd64"
SYSTEM_TYPE="server"
ENVIRONMENT="production"

<a id="system-capabilities"></a>
# System capabilities
FEATURES="web,database,monitoring"
LOCALE="en_US"
VERSION="1.0"
```

<a id="examples-of-real-world-scenarios"></a>
## Contoh Skenario Dunia Nyata

<a id="example-1-multimedia-server"></a>
### Contoh 1: Server Multimedia

**`packages.list`:**
```text
<a id="basic-multimedia-codecs---always"></a>
# Basic multimedia codecs - always
gstreamer1.0-plugins-base
gstreamer1.0-plugins-good

<a id="additional-codecs---not-for-minimal-installation"></a>
# Additional codecs - not for minimal installation
gstreamer1.0-plugins-bad -st=minimal
gstreamer1.0-plugins-ugly -st=minimal
gstreamer1.0-libav -st=minimal

<a id="professional-tools---only-for-full-configuration"></a>
# Professional tools - only for full configuration
ffmpeg +st=media-server
vlc +st=media-server

---

<a id="distribution-specific-packages-from-backports-for-older-distributions"></a>
# Distribution-specific packages from backports for older distributions
ffmpeg @bookworm-backports +d=bookworm
```

<a id="example-2-web-server-with-various-configurations"></a>
### Contoh 2: Web Server dengan Berbagai Konfigurasi

**`packages.list`:**
```text
<a id="basic-web-server-components"></a>
# Basic web server components
nginx
openssl

<a id="database---only-for-full-installations"></a>
# Database - only for full installations
mysql-server +st=full-server -{env=minimal}
postgresql +st=database-server

<a id="php---for-web-servers"></a>
# PHP - for web servers
php-fpm +feat=php
php-mysql +{feat=php&st=full-server}

<a id="monitoring---not-for-development-environment"></a>
# Monitoring - not for development environment
prometheus-node-exporter -env=development
htop +env=production
```

<a id="example-3-container-platform"></a>
### Contoh 3: Platform Container

**`packages.list`:**
```text
<a id="basic-containerization-tools"></a>
# Basic containerization tools
docker.io
containerd

<a id="kubernetes---only-for-cluster-installations"></a>
# Kubernetes - only for cluster installations
kubectl +st=k8s-node
kubelet +st=k8s-master
kubeadm +st=k8s-master

<a id="container-monitoring"></a>
# Container monitoring
docker-compose +env=development
portainer +feat=gui

<a id="network-tools---exclude-for-minimal-installations"></a>
# Network tools - exclude for minimal installations
bridge-utils -st=minimal
iptables-persistent -st=minimal
```

<a id="example-4-advanced-filter-usage"></a>
### Contoh 4: Penggunaan Filter Lanjutan

**`packages.list`:**
```text
<a id="complex-conditions-for-databases"></a>
# Complex conditions for databases
postgresql +{st=database-server&env=production} +arch=amd64
mysql-server +{st=web-server|st=full-server} -env=minimal

<a id="monitoring-with-exclusions"></a>
# Monitoring with exclusions
prometheus +env=production -st=desktop
grafana +{env=production|env=staging} +feat=monitoring

<a id="alternatives-with-conditions"></a>
# Alternatives with conditions
nginx +st=web-server || apache2 +st=legacy-server || lighttpd -st=full-server

<a id="localization-for-different-environments"></a>
# Localization for different environments
language-pack-en +locale=en_US +env=production
language-pack-ru +locale=ru_RU -{env=minimal&st=embedded}
fonts-dejavu +{locale=ru_RU|locale=de_DE} +feat=gui
```

<a id="optimization-tips"></a>
## Tips Optimasi

<a id="organizing-package-lists"></a>
### Mengatur Daftar Paket

1. **Mengelompokkan berdasarkan fungsionalitas:**
```text
#=== System ===
systemd
dbus

#=== Network ===
network-manager
wireless-tools

#=== Multimedia ===
pulseaudio
alsa-utils
```

2. **Menggunakan antrean untuk dependensi:**
```text
<a id="base-system---first-queue"></a>
# Base system - first queue
build-essential
pkg-config
---
<a id="development-libraries---second-queue"></a>
# Development libraries - second queue
libgtk-3-dev
libqt5-dev
---
<a id="applications---third-queue"></a>
# Applications - third queue
gedit
qtcreator
```

3. **Mengoptimalkan kondisi:**
```text
<a id="inefficient"></a>
# Inefficient
package1 +st=server +env=production
package2 +st=server +env=production
package3 +st=server +env=production

<a id="better-to-group"></a>
# Better to group
package1 +{st=server&env=production}
package2 +{st=server&env=production}
package3 +{st=server&env=production}
```

<a id="performance"></a>
### Performa

- Gunakan antrean prioritas untuk paket penting
- Minimalkan jumlah antrean
- Kelompokkan paket terkait dalam satu antrean
- Gunakan caching APT untuk build berukuran besar

<a id="troubleshooting"></a>
## Pemecahan Masalah

<a id="common-issues"></a>
### Masalah Umum

**Masalah:** Paket tidak terpasang meskipun kondisi sudah benar
**Solusi:** Periksa dengan flag `-vv` untuk informasi filter yang lebih detail

**Masalah:** CondinAPT berhenti pada paket wajib
**Solusi:** Periksa ketersediaan paket di repository atau gunakan fallback. Lihat bagian [Penanganan Error dan Pemulihan](#error-handling-and-recovery)

**Masalah:** Perilaku tidak terduga pada versi paket
**Solusi:** Gunakan [mode simulasi](#operating-modes-and-debugging) (`-s`) untuk verifikasi

<a id="debugging-filters"></a>
### Debugging Filter

```bash
<a id="check-a-specific-package"></a>
# Check a specific package
echo "package-name +condition" | ./condinapt -l /dev/stdin -c system.conf -s -vv

<a id="check-the-entire-list-in-simulation-mode"></a>
# Check the entire list in simulation mode
./condinapt -l packages.list -c system.conf -s -vv
```

<a id="checking-package-availability"></a>
### Memeriksa Ketersediaan Paket

```bash
<a id="check-without-installation"></a>
# Check without installation
./condinapt -l packages.list -c system.conf -C

<a id="view-package-information"></a>
# View package information
apt-cache policy package-name
apt-cache madison package-name
```
