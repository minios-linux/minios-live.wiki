<a id="backing-up-minios"></a>
# Mencadangkan MiniOS

Cadangan adalah cara pemulihan yang andal untuk MiniOS. Dokumentasi tidak menjanjikan prosedur perbaikan umum untuk bootloader, sistem file, atau kontainer persistensi yang rusak. Simpan salinan yang dapat dipulihkan sebelum mengubah rilis, kernel, tata letak penyimpanan, atau sesi penting.

<a id="what-to-back-up"></a>
## Data yang perlu dicadangkan

Simpan bagian yang tidak bisa begitu saja dibuat ulang dari image MiniOS:

- file pribadi, termasuk data aplikasi tersembunyi yang penting bagi Anda;
- `config.conf`, file `config.conf.d` yang telah ditinjau, serta perubahan menu boot atau parameter boot yang disengaja;
- modul `.sb`buatan pengguna dan catatan rilis MiniOS yang menjadi sasaran pembuatannya;
- sesi persisten yang berisi status sistem atau aplikasi yang Anda perlukan;
- kunci enkripsi, kredensial pemulihan, dan rahasia lain yang disimpan terpisah dari cadangan yang dilindunginya.

File yang disimpan di luar lapisan sesi, misalnya di lokasi data pengguna terpisah, harus dicadangkan secara terpisah. Jangan berasumsi bahwa arsip sesi mencakup data yang dipasang dari sistem file lain.

<a id="export-persistent-sessions"></a>
## Ekspor sesi persisten

**Sesi DynFileFS lama (format 400 dan 500):** lakukan pencadangan pertama saat kontainer tidak terpasang. Salin seluruh penyimpanan sesi ke perangkat lain, atau buat image seluruh perangkat dalam keadaan offline. Session Manager menolak ekspor logis yang mengharuskan konversi sumber. Jangan pasang satu-satunya salinan untuk menyiapkannya agar dapat diekspor: pemasangan biasa dapat mengonversinya langsung ke format 600, yang tidak dapat dibuka oleh initrd boot lama. Lihat [Sesi dan persistensi](Sessions-and-Persistence-id) sebelum menggunakan salinan tersebut.

Manajer Sesi MiniOS dapat mengekspor **yang tidak berjalan** `native`, `dynfilefs`, `dynblk`, `vmdk`, atau `raw` sesi, termasuk bentuk terenkripsi LUKS2 yang didukung, ke arsip terverifikasi. Identifikasi sesi terlebih dahulu:`.tar.zst` arsip terverifikasi. Identifikasi sesi terlebih dahulu:

```bash
sudo minios-session list
sudo minios-session running
```

Kemudian boot sesi lain atau **Mulai tanpa menyimpan** dan ekspor sesi yang tidak aktif:

```bash
sudo minios-session export <id> /path/to/session.tar.zst
```

Ekspor ini merupakan salinan logis dari konten sesi, bukan salinan kontainer penyimpanannya byte demi byte. Simpan di perangkat lain.

Untuk sesi yang backend Raw, DynFileFS, DynBlk, atau VMDK-nya dibungkus LUKS2, arsip berisi file logis yang telah didekripsi. Lindungi arsip secara terpisah jika data harus tetap terenkripsi.

<a id="squashfs-sessions"></a>
### Sesi SquashFS

Manajer Sesi saat ini tidak mengekspor atau menyalin sesi SquashFS. Gunakan **Simpan Sekarang** sebelum mematikan perangkat agar snapshot saat ini lengkap, lalu lindungi file penting secara terpisah. Jika Anda memerlukan salinan lengkap seluruh perangkat MiniOS yang dapat dipulihkan, buat image perangkat saat offline.

Jangan mengandalkan penyalinan manual direktori sesi yang terpasang atau merekonstruksi `session.conf`, segmen DynFileFS, file pendukung DynBlk, atau metadata kontainer lainnya sebagai metode pencadangan. Cadangan DynBlk manual byte demi byte hanya aman saat volume dilepas dan harus mempertahankan semua bagian `volume*.db` yang ada, termasuk nomor dengan empat digit atau lebih, persis seperti aslinya; pencadangan logis `minios-session export` lebih disarankan.

<a id="ram-sessions-and-ventoy-persistence-images"></a>
## sesi RAM dan image persistensi Ventoy

Sebelum mencadangkan penyimpanan yang digunakan oleh sebuah `perchtoram` sesi, simpan secara eksplisit status RAM kembali ke penyimpanan asal atau sebagai sesi baru. Jika tidak, salinan offline dari media asli hanya berisi status terakhir yang tersimpan. Penyimpanan memerlukan media asli yang dapat ditulis dan identitasnya yang tercatat; lihat [Sesi dan persistensi](Sessions-and-Persistence-id).

Backend Persistence Plugin Ventoy yang dipilih adalah satu lingkungan ext4, bukan sesi MiniOS bernomor, dan tidak dapat diekspor melalui Session Manager. Matikan dengan benar sebelum menyalin seluruh image backend dari sistem lain; simpan juga konfigurasi Ventoy-nya. Simpan cadangan terpisah untuk file pribadi yang penting.

<a id="back-up-configuration-and-modules"></a>
## Cadangkan konfigurasi dan modul

Pada media MiniOS yang dapat ditulis, simpan `minios/config.conf`, `minios/config.conf.d/`, dan modul buatan pengguna yang disimpan di `minios/modules/`.
Catat juga parameter boot kustom atau perubahan menu boot yang tidak terlihat jelas dari file-file tersebut.

Modul yang dibuat untuk satu rilis MiniOS belum tentu cocok untuk rilis lainnya.
Simpan kode sumber atau resep yang diperlukan untuk membangun ulang modul kustom yang penting.

<a id="create-a-whole-device-image"></a>
## Buat image seluruh perangkat

Image seluruh perangkat berguna jika Anda ingin menyimpan tabel partisi, file boot, modul, konfigurasi, sesi, dan data lainnya sekaligus. Buat image saat perangkat offline: matikan MiniOS lalu buat image perangkat dari sistem lain yang sedang berjalan.

[Utilitas Disk](Drive-Utility-id) menyediakan operasi **Buat Image** dan **Tulis Image**. Simpan image di perangkat fisik lain. Memulihkan image seluruh perangkat akan menimpa target yang dipilih, jadi pastikan model dan kapasitas target sebelum menulis image.

Image perangkat merupakan pelengkap, bukan pengganti, cadangan terpisah untuk file pribadi yang penting.

<a id="restore-a-session-archive"></a>
## Pulihkan arsip sesi

Mengimpor arsip Session Manager akan membuat sesi bernomor baru; sesi yang sudah ada tidak akan ditimpa:

```bash
sudo minios-session import /path/to/session.tar.zst --auto-convert
```

Pemeriksaan kompatibilitas dilakukan selama impor. Periksa sesi yang diimpor sebelum mengaktifkannya dan pertahankan sesi yang diketahui berfungsi sampai salinan yang dipulihkan selesai diuji.

Saat beralih ke rilis MiniOS lain, sebaiknya migrasikan data pribadi dan konfigurasi yang dipilih. Jangan menganggap sesi lama secara keseluruhan atau modul kustom kompatibel dengan rilis baru hanya karena dapat disalin ke sana.

Lihat [Sesi dan persistensi](Sessions-and-Persistence-id) untuk pengelolaan sesi dan [Memperbarui MiniOS](Updating-MiniOS-id) untuk beralih antar rilis MiniOS.
