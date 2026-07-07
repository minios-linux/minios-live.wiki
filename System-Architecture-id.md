<a id="minios-system-architecture"></a>
# Arsitektur Sistem MiniOS

Dokumen ini memberikan gambaran teknis tentang arsitektur MiniOS. Penjelasan mencakup bagaimana komponen sistem saling berinteraksi untuk menciptakan distribusi Live Linux yang portabel.

<a id="overview"></a>
## Ikhtisar

MiniOS didasarkan pada arsitektur modular dengan menggunakan sistem file berlapis dan modul SquashFS. Struktur ini memastikan fleksibilitas, portabilitas, serta kemampuan untuk mempertahankan data saat dijalankan dari media yang dapat dilepas.

<a id="key-components"></a>
## Komponen Utama

<a id="1-boot-system"></a>
### 1. Sistem Boot

- **Bootloader:** ISOLINUX/SYSLINUX untuk Legacy BIOS dan GRUB untuk UEFI.
- **Proses Boot:** Bootloader menjalankan kernel dan `initramfs`, yang menginisialisasi perangkat keras dan me-mount sistem file, setelah itu lingkungan grafis akan dimulai.

<a id="2-file-system-architecture"></a>
### 2. Arsitektur Sistem File

Sistem menggunakan struktur berlapis, di mana setiap lapisan menjalankan fungsinya.

```mermaid
graph TD
    subgraph "File System Layers"
        A("User Space")
        B("OverlayFS (Read/Write)")
        C("Additional .sb Modules")
        D("Base .sb Modules")
        E("Kernel + InitramFS")
    end
    A --> B --> C --> D --> E
```

**Deskripsi Lapisan:**
1.  **Lapisan Boot:** Berisi kernel Linux dan `initramfs`.
2.  **Lapisan Dasar:** Inti MiniOS dalam bentuk modul SquashFS terkompresi.
3.  **Lapisan Modul:** Perangkat lunak tambahan dalam bentuk file SquashFS terpisah.
4.  **Lapisan Overlay:** Memungkinkan penyimpanan perubahan pengguna.

<a id="3-modular-system"></a>
### 3. Sistem Modular

**Modul SquashFS (.sb):**
- **01-kernel.sb:** Kernel Linux dan driver.
- **02-firmware.sb:** Firmware untuk perangkat keras.
- **03-gui-base.sb:** Komponen antarmuka grafis dasar.
- **04-desktop.sb:** Lingkungan desktop.
- **05-apps.sb:** Paket aplikasi.

**Pemrosesan Modul:**
- Modul dimuat sesuai urutan nomornya.
- Setiap modul di-mount sebagai lapisan "read-only".
- Modul dengan nomor lebih tinggi dapat menimpa file dari modul dengan nomor lebih rendah.

<a id="runtime-architecture"></a>
## Arsitektur Runtime

<a id="live-system-components"></a>
### Komponen Sistem Live

- **`live-config`:** Bertanggung jawab untuk penyiapan awal perangkat keras dan pembuatan user `live`.
- **Sistem Persistensi:** Memungkinkan data disimpan antar sesi.

**Struktur Penyimpanan di USB Drive:**
```text
/minios/
├── boot/      # Kernel and boot files
├── modules/   # SquashFS modules
└── changes/   # Storage for persistent data
```
