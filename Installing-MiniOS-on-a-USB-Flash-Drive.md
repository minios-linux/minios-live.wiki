% Full Guide to Installing MiniOS on a USB Flash Drive

# Full Guide to Installing MiniOS on a USB Flash Drive

- [Full Guide to Installing MiniOS on a USB Flash Drive](#full-guide-to-installing-minios-on-a-usb-flash-drive)
  - [1. Download the MiniOS ISO File](#1-download-the-minios-iso-file)
  - [2. Create a Bootable USB Drive](#2-create-a-bootable-usb-drive)
    - [Original Method (Windows/Linux/MacOS)](#original-method-windowslinuxmacos)
    - [Using Rufus (Windows)](#using-rufus-windows)
    - [Using UNetbootin (Windows/Linux/MacOS)](#using-unetbootin-windowslinuxmacos)
    - [Using Ventoy (Windows/Linux)](#using-ventoy-windowslinux)
    - [Using Balena Etcher (Windows/Linux/MacOS)](#using-balena-etcher-windowslinuxmacos)
    - [Using `dd` (Linux)](#using-dd-linux)
    - [Using `dd` (MacOS)](#using-dd-macos)
  - [3. Booting from the USB Drive](#3-booting-from-the-usb-drive)
  - [4. Notes](#4-notes)

## 1. Download the MiniOS ISO File
- Download the MiniOS ISO file from the official website.

## 2. Create a Bootable USB Drive

### Original Method (Windows/Linux/MacOS)

1. Copy the `/minios/` folder to the root of your disk (e.g., `E:\minios\`).
2. Navigate to the `/minios/boot/` directory on your USB device or hard disk.
3. Locate the `bootinst.bat` file (for Windows) or `bootinst.sh` file (for Linux and MacOS).
4. Run the file by double-clicking on it to make the necessary changes to your device's master boot record.

### Using Rufus (Windows)

- Rufus is a utility that helps format and create bootable USB flash drives.
  1. Open Rufus.
  2. Select your USB drive.
  3. Choose the MiniOS ISO file.
  4. Start the process.

### Using UNetbootin (Windows/Linux/MacOS)

- UNetbootin can create a bootable Live USB drive.
  1. Open UNetbootin.
  2. Select the MiniOS ISO file.
  3. Choose your USB drive.
  4. Click 'OK'.

### Using Ventoy (Windows/Linux)

- Ventoy is an open-source tool that allows you to create a bootable USB drive by simply copying ISO files onto it.
  1. Install Ventoy to your USB drive.
  2. Copy the MiniOS ISO file directly to the USB.

### Using Balena Etcher (Windows/Linux/MacOS)

- Balena Etcher is a cross-platform utility that writes images to drives.
  1. Select the MiniOS ISO file.
  2. Choose your USB drive.
  3. Click "Flash!".

### Using `dd` (Linux)

1. Identify your USB drive with `lsblk`.
2. Unmount the disk with `umount /dev/sdX`.
3. Execute:
   ```sh
   sudo dd if=/path/to/minios.iso of=/dev/sdX bs=4M; sync
   ```

### Using `dd` (MacOS)

1. Identify your USB drive with `diskutil list`.
2. Unmount the disk with `diskutil unmountDisk /dev/diskX`.
3. Execute:
   ```sh
   sudo dd if=/path/to/minios.iso of=/dev/rdiskX bs=1m
   ```

## 3. Booting from the USB Drive

1. Reboot your computer.
2. Select the USB drive in your computer's boot menu to boot from it.

## 4. Notes

- The boot installer does not support multiboot; only MiniOS will be bootable from the drive.
- Your disk must use the `msdos` partition scheme (use MBR, not GPT).
- The drive must be formatted with one of the supported file systems: FAT32, NTFS, ext2, ext3, ext4, btrfs.

---

**Reminder:** The original installation method is the primary recommendation, but you can also use Rufus, UNetbootin, Ventoy, Balena Etcher, or `dd` as alternatives on Windows, Linux, and MacOS. However, keep in mind that the persistence feature will not work when using Ventoy, Balena Etcher, or `dd`.