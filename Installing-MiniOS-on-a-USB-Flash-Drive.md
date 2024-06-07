## 🌐 Full Guide to Installing MiniOS on a USB Flash Drive 🌐

### Step 1: Download the MiniOS ISO File 📥
- Download the MiniOS ISO file from the official website.

### Step 2: Create a Bootable USB Drive 🛠

#### Original Method (Windows/Linux/MacOS)
1. Copy the /minios/ folder to the root of your disk (e.g., E:\minios\).
2. Navigate to the /minios/boot/ directory on your USB device or hard disk.
3. Locate the bootinst.bat file (for Windows) or bootinst.sh file (for Linux and MacOS).
4. Run the file by double-clicking on it to make the necessary changes to your device's master boot record.

#### Using Rufus (Windows)
- Rufus is a utility that helps format and create bootable USB flash drives.
- Open Rufus, select your USB drive, choose the MiniOS ISO file, and start the process.

#### Using UNetbootin (Windows/Linux/MacOS)
- UNetbootin can create a bootable Live USB drive.
- Open UNetbootin, select the MiniOS ISO file, choose your USB drive, and click 'OK'.

#### Using Ventoy (Windows/Linux)
- Ventoy is an open-source tool that allows you to create a bootable USB drive by simply copying ISO files onto it.
- Install Ventoy to your USB drive and then copy the MiniOS ISO file directly to the USB.

#### Using Balena Etcher (Windows/Linux/MacOS)
- Balena Etcher is a cross-platform utility that writes images to drives.
- Select the MiniOS ISO file, choose your USB drive, and click "Flash!".

#### Using dd (Linux)
- Identify your USB drive with lsblk.
- Unmount the disk with umount /dev/sdX.
- Execute sudo dd if=/path/to/minios.iso of=/dev/sdX bs=4M; sync.

#### Using dd (MacOS)
- Identify your USB drive with diskutil list.
- Unmount the disk with diskutil unmountDisk /dev/diskX.
- Execute sudo dd if=/path/to/minios.iso of=/dev/rdiskX bs=1m.

### Step 3: Booting from the USB Drive 💻
- Reboot your computer and select the USB drive in your computer's boot menu to boot from it.

### 📝 Notes:
- The boot installer does not support multiboot; only MiniOS will be bootable from the drive.
- Your disk must use the msdos partition scheme (use MBR, not GPT).
- The drive must be formatted with one of the supported file systems: FAT32, NTFS, ext2, ext3, ext4, btrfs. 

⚠️Remember, the original installation method is the primary recommendation, but you can also use Rufus, UNetbootin, Ventoy, Balena Etcher or dd as alternatives on Windows, Linux, and MacOS. However, keep in mind that the persistence feature will not work when using Ventoy, Balena Etcher or dd.⚠️