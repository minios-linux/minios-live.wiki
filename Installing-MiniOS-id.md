<a id="installing-minios"></a>
# Menginstal MiniOS

Panduan ini menjelaskan berbagai cara untuk menginstal MiniOS pada perangkat penyimpanan.

<a id="1-download-the-minios-iso-file"></a>
## 1. Unduh Berkas ISO MiniOS

- Unduh berkas ISO MiniOS dari situs resmi.

<a id="2-create-a-bootable-drive"></a>
## 2. Membuat Drive Bootable

Pilih salah satu metode berikut:

- [Metode Original](Original-Method-id)
- [Menggunakan Rufus](Rufus-id) (Windows) (Direkomendasikan)
- [Menggunakan UNetbootin](UNetbootin-id) (Windows/Linux/MacOS)
- [Menggunakan Ventoy](Ventoy-id) (Windows/Linux) (Direkomendasikan)
- [Menggunakan Balena Etcher](Balena-Etcher-id) (Windows/Linux/MacOS) (Direkomendasikan)
- [Menggunakan `dd`](dd-id) (Linux/MacOS) (Direkomendasikan)
- [Menggunakan Drive Utility](Drive-Utility-id) (Linux) (Direkomendasikan)
- [Menggunakan MiniOS Installer](MiniOS-Installer-id) (Direkomendasikan, hanya untuk MiniOS)

<a id="3-booting-from-the-drive"></a>
## 3. Booting dari Drive

1.  Restart komputer Anda.
2.  Pilih drive bootable di menu boot komputer Anda untuk melakukan boot dari drive tersebut.

<a id="4-notes"></a>
## 4. Catatan

- Boot installer tidak mendukung multiboot; hanya MiniOS yang dapat di-boot dari drive.
- Disk Anda harus menggunakan skema partisi `msdos` (gunakan MBR, bukan GPT).
- Drive harus diformat dengan salah satu sistem file yang didukung: FAT32, NTFS, ext2, ext3, ext4, btrfs.

---


**Pengingat:** Metode instalasi original tidak lagi menjadi rekomendasi utama karena dapat menyulitkan pengguna pemula. Saat menggunakan Balena Etcher, `dd`, atau Drive Utility, partisi untuk menyimpan perubahan akan dibuat secara otomatis.
