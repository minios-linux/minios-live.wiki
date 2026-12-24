# Updating MiniOS

How you update depends on how MiniOS was installed. Both types can run from a USB drive or an internal disk.

- **Classic (Native)**: the system boots from an ordinary writable root filesystem. Update packages with APT.
- **Modular (Live)**: the system boots from compressed `.sb` modules. You can update packages within a session or install a new image to change the MiniOS release.

If you are unsure, run `findmnt -no FSTYPE /`. On MiniOS, `aufs` or `overlay` normally indicates a live system. A root filesystem such as `ext4` or `btrfs` normally indicates a classic installation. A live session stored in a directory may also be called `native` in Session Manager. That name describes how changes are saved, not the installation type.

## Classic (Native) installation: update with APT

**You do not need to download a new ISO, replace the image or reinstall the system.** A Native installation boots from a writable root filesystem and no longer uses the MiniOS image. Run:

```bash
sudo apt update
sudo apt upgrade
```

APT installs available updates for your installed packages from the enabled repositories. Review the proposed changes before confirming. If a newer MiniOS image includes applications you do not have, install the ones you want separately. **For routine updates on a Native installation, you can stop here.**

## Live: update packages in one session

You can run the same APT commands in a live session. Updated files take precedence over the files in the read-only modules and consume space in the writable layer. Save the session to keep the changes after reboot. A fresh session still uses the packages in the original modules.

## Live: move to a new MiniOS release

MiniOS does not support upgrading a modular installation in place. Changing APT sources and running `dist-upgrade` will not replace the modules and boot files. Do not copy a new `minios/` directory over the old one. The safest way to move to a new release is to install it on a second drive and transfer your files. Do not erase any data on the old drive until you have tested the new one.

### 1. Save your work on the old system

On a modular live system, run these commands before shutting down to record your release, edition and current session:

```bash
cat /etc/minios-release
sudo minios-session running
sudo minios-session list
```

1. Copy your documents and any important hidden files, such as browser profiles and SSH keys, to a different device. Include files stored outside your home directory or on separate partitions. Open a few files from the backup to check it.
2. Note which applications you installed. Save your custom modules, their build recipes and any changes to `minios/config.conf` or the boot menu for reference.
3. If you work in RAM, save changes before shutting down. For a SquashFS session, use **Save Now**. Session Manager cannot export SquashFS sessions. For the Ventoy Persistence Plugin, back up the detached persistence image and its Ventoy configuration separately.

::: warning Before opening an older DynFileFS container
Shut down the old system and back up the **entire detached container**, including all its parts. The first writable mount of a format 400 or 500 container can convert it to format 600 in place. Older tools cannot reopen it. If the split size is an odd number of MiB, conversion is refused. Use the old system to copy your files out instead.
:::

If you want to migrate a session, complete the export described below **before reusing the old drive**. If you have only one USB drive, make a [whole-device backup](Backing-Up-MiniOS) from another system. Writing the new ISO can erase the entire drive, including sessions and ordinary files.

### 2. Install and test the new release

1. Check [hardware compatibility](Hardware-Compatibility) and choose an edition and architecture. Download the ISO and matching `.iso.sha256` file from the same [MiniOS release](https://github.com/minios-linux/minios-live/releases). [Verify the download](Verifying-Downloads) before writing the image.
2. Disconnect the old drive and the backup before writing the new drive. Check the target model and capacity. Choose an [installation method](Installation-Methods). To keep numbered sessions and `.sb` modules, choose **Live** in [MiniOS Installer](MiniOS-Installer) and use writable storage.
3. Boot the new drive with **Start without saving**. Run `cat /etc/minios-release` and check that the version and edition match the image you chose. Test the display, network, sound and access to your disks. Changes made in this temporary boot will be lost.
4. Reboot and choose **Start a new session**. Create a test file in your home directory, save the session if required, then reboot into that same session. Check that the file is still there before restoring your data.

### 3. Restore your files and applications

Start with personal files. Reinstall applications on the new system, close them and restore only the settings you need. For example, restore a browser profile rather than replacing all of `~/.config`. This approach works even if the old session is incompatible.

Reapply individual boot and configuration changes to the new files. Keep the kernel, initramfs and base modules from the same release. Before retiring the old drive, restart with only the new drive connected. Open your documents, check your applications and confirm that new changes survive a reboot.

## Optional: recover a saved session

If you need more than individual files, try this on a **copy**. Keep the fresh session as a fallback. These steps require Session Manager and a supported, inactive session.

On the old drive, select **Start without saving** (called **Fresh start** in older releases). Check the session number again:

```bash
sudo minios-session list
```

The following example exports session 3 to a separate drive mounted at `/media/live/BACKUP`. Substitute your own number and mount point.

```bash
sudo minios-session export 3 /media/live/BACKUP/session-3.tar.zst
```

The archive contains **unencrypted files**, even if the session used LUKS. Protect the backup. Import creates an unencrypted session by default. If you need encryption, select LUKS explicitly as described in [Sessions and persistence](Sessions-and-Persistence).

Boot the new drive, mount the backup and try a normal import:

```bash
sudo minios-session import /media/live/BACKUP/session-3.tar.zst
```

If the version, edition or union filesystem differs, normal import can refuse the archive. You can return to the file restore method above. To try the archive in a separate session despite the mismatch, use:

```bash
sudo minios-session import /media/live/BACKUP/session-3.tar.zst --auto-convert
```

`--auto-convert` selects a suitable storage mode. It does **not** upgrade the software in the session. Note the **new** session number printed on success. Reboot, open **Choose a saved session** and select that number. If you see an incompatibility warning, you can return to the list or reset the imported copy:

- **Reset, keep data** removes system-installed applications and resets ordinary system settings. Choose this if you are unsure whether the old settings still apply.
- **Reset, keep settings** removes system-installed applications but retains system settings. Use it only if you know those settings still apply.

Both options keep `/home`, `/root`, accounts, passwords and personal settings. Reset needs room for a second copy of the retained data. If old settings cause problems, boot the fresh session and restore files selectively.

## Updating live modules and the kernel

You can replace individual custom modules without changing the MiniOS release. Rebuild modules that contain package records for the target system. Do not mix a legacy `dpkg` status file with per-package records. Test data-only modules one at a time. See [Managing modules](Managing-Modules).

For a live kernel update, keep the kernel module, `vmlinuz` and initramfs together. Installing a `linux-image` package with APT in a live session does not update the kernel that the bootloader starts. Follow [Managing kernels](Managing-Kernels).
