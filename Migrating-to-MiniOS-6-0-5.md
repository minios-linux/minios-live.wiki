# Moving from MiniOS 5.1.1 or 6.0.0–6.0.4 to 6.0.5

How you update depends on the installation mode, even if you boot from an internal disk.

## Classic (Native) installation: update with APT

**You do not need to download a new ISO, replace the image or reinstall the system.** A Native installation boots from a writable root filesystem and no longer uses the MiniOS image. Run:

```bash
sudo apt update
sudo apt upgrade
```

APT will install available updates for installed packages from the enabled repositories. Applications added to the 6.0.5 ISO are not automatically installed just because they are in that image. Install any you want separately. **If you use Native, you can stop here.**

## Modular live installation: move to a new image

If you boot from `.sb` modules, you can go straight to **6.0.5**. You do not need to install the intervening releases. The safest way is to put 6.0.5 on a second USB drive, start a fresh session and copy your files across. Do not erase the old drive until you have tested the new one.

There is no supported in-place upgrade, even from 6.0.4. `apt upgrade` changes packages in the current system. It does not replace the read-only MiniOS modules or the boot files. Do not copy the new `minios/` directory over the old one.

## 1. Save your work on the old system

On a modular live system, run these commands before shutting down to record your release, edition and current session:

```bash
cat /etc/minios-release
sudo minios-session running
sudo minios-session list
```

1. Copy your documents and any important hidden files, such as browser profiles and SSH keys, to a different device. Include files stored outside your home directory or on separate partitions. Open a few files from the backup to check it.
2. Note which applications you installed. Save your custom modules, their build recipes and any changes to `minios/config.conf` or the boot menu for reference.
3. If you work in RAM, save changes before shutting down. For a SquashFS session, use **Save Now**. Session Manager cannot export SquashFS sessions. For the Ventoy Persistence Plugin, back up the detached persistence image and its Ventoy configuration separately.

::: warning Before opening a 5.1.1 DynFileFS container in MiniOS 6
Shut down the old system and back up the **entire detached container**, including all its parts. The first writable mount of a format 400 or 500 container can convert it to format 600 in place. Older tools cannot reopen it. If the split size is an odd number of MiB, conversion is refused. Use the old system to copy your files out instead.
:::

If you want to migrate a session, complete the export described below **before reusing the old drive**. If you have only one USB drive, make a [whole-device backup](Backing-Up-MiniOS) from another system. Writing the new ISO can erase the entire drive, including sessions and ordinary files.

## 2. Install and test 6.0.5

1. Download the ISO and matching `.iso.sha256` file from the [MiniOS 6.0.5 release](https://github.com/minios-linux/minios-live/releases/tag/v6.0.5). [Verify the download](Verifying-Downloads) using the actual 6.0.5 filename. On older 32-bit machines, check [hardware compatibility](Hardware-Compatibility): Debian 13 i386 requires SSE2.
2. Disconnect the old drive and the backup before writing the new drive. Check the target model and capacity. Choose an [installation method](Installation-Methods). To keep numbered sessions and `.sb` modules, choose **Live** in [MiniOS Installer](MiniOS-Installer) and use writable storage.
3. For a live installation, boot the new drive with **Start without saving**. Check `cat /etc/minios-release` for `VERSION="6.0.5"`. Test the display, network, sound and access to your disks. Changes made in this temporary boot will be lost.
4. Reboot and choose **Start a new session**. Create a test file in your home directory, save the session if required, then reboot into that same session. Check that the file is still there before restoring your data.

## 3. Restore your files and applications

For **5.1.1**, start with personal files. Reinstall applications on 6.0.5, close them and restore only the settings you need. For example, restore a browser profile rather than replacing all of `~/.config`. For **6.0.0–6.0.4**, the same approach works even if the old session is marked incompatible.

Reapply individual boot and configuration changes to the new files. Keep the 6.0.5 kernel, initramfs and base modules together. Rebuild custom modules that carry package records for the new system: do not mix a legacy `dpkg` status file with per-package records. Test data-only modules one at a time. See [Managing modules](Managing-Modules).

## Optional: recover a saved session

If you need more than individual files, try this on a **copy**. Keep the fresh 6.0.5 session as a fallback. These steps require Session Manager and a supported, inactive session.

On the old drive, select **Fresh start** in 5.1.1 or **Start without saving** in 6.0.x. Check the session number again:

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

- **Reset, keep data** removes system-installed applications and resets ordinary system settings. Prefer this when moving from 5.1.1.
- **Reset, keep settings** removes system-installed applications but retains system settings. Use it only if you know those settings still apply.

Both options keep `/home`, `/root`, accounts, passwords and personal settings. Reset needs room for a second copy of the retained data. If old settings cause problems, boot the fresh session and restore files selectively.

Before retiring the old drive, restart once more with only the new drive connected. Open your documents, check your applications and confirm that new changes survive a reboot.
