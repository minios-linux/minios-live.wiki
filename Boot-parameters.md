# Command line parameters

## How to Use Boot Parameters
Boot parameters, also known as kernel parameters, are commands that you can enter to customize the boot process of MiniOS. They can be used to disable hardware detection, start MiniOS from a specific device, and more.

### For Syslinux:
- Press <kbd>Esc</kbd> during the MiniOS boot sequence to access the boot menu.
- Press <kbd>Tab</kbd> to edit the boot options.
- Enter your desired parameters and press Enter to boot.

### For Grub:
- Press <kbd>E</kbd> when you see the grub menu.
- Edit the boot parameters at the end of the command line.
- Press <kbd>F10</kbd> to boot with the new settings.

## Boot Parameters Table
The table below lists the boot parameters available in MiniOS, their functions, and examples of how to use them.

| Parameter | Description | Example Usage | Available in Version |
|---|---|---|---|
| `from` | Loads MiniOS data from a specified directory, device, or ISO file. | `from=/minios/`<br>`from=/Downloads/minios.iso`<br>`from=http://domain.com/minios.iso`<br>`from=/dev/sr0/minios`<br>`from=/dev/disk/by-label/MyFlash/minios`<br>`from=askdisk`<br>`from=askdisk/customdir` | 4, Nightly |
| `load` | Enables loading of specified `.sb` modules using a regular expression. | `load=00-core`<br>`load=core,minios,kernel,firmware`<br>`load=00,01,02`<br>`load=00-03` | 4, Nightly |
| `noload` | Disables loading of specified `.sb` modules using a regular expression. | `noload=05-xfce-apps`<br>`noload=xfce-apps,firefox`<br>`noload=05,06`<br>`noload=04-06` | 4, Nightly |
| `nosound` | Disables sound at startup. (Only applicable in the Fluxbox environment.) | `nosound` | 4, Nightly (Fluxbox only) |
| `perchdir` | Selects a profile or performs an action with a profile. Accepts the profile number or the keywords `resume` (resume previous session), `new` (start a new session), or `ask` (select session at startup). If omitted, MiniOS starts in "clean" mode. | `perchdir=1`<br>`perchdir=resume`<br>`perchdir=new`<br>`perchdir=ask`<br>`perchdir=/dev/sda1/changes`<br>`perchdir=/dev/disk/by-label/MyFlash/changes`<br>`perchdir=askdisk`<br>`perchdir=askdisk/customdir` | 4, Nightly |
| `perchsize` | Sets the size of the DynFileFS virtual file system (in MB), used for storing data on non-Linux file systems (e.g., FAT32, NTFS). Defaults to 16GB.  Use this option if your target disk is smaller. | `perchsize=4000`<br>`perchsize=32000` | 4, Nightly |
| `dynfilefs` | Forces DynFileFS permanent changes files even on Linux filesystems. | `dynfilefs` | 4, Nightly |
| `casper-rw` | Forces casper-rw (raw image file) permanent changes files. | `casper-rw` | Nightly |
| `toram` | Copies the system to RAM. | `toram` | 4, Nightly |
| `text` | Disables the X server and starts in text console mode. | `text` | 4, Nightly |
| `debug` | Enables debugging output during startup. | `debug` | 4, Nightly |
| `nozram` | Disables zram swap. | `nozram` | 4, Nightly |
| `zramsize` | Sets the zram swap size (in MB). | `zramsize=512`<br>`zramsize=2048` | 4, Nightly |
| `zramcomp` | Specifies the zram compression algorithm.  Available options for Debian 12: `lzo`, `lzo-rle`, `lz4`, `lz4hc`, `zstd`. Defaults to `lzo-rle`. | `zramcomp=lzo`<br>`zramcomp=lz4` | 4, Nightly |
| `root_password` | Sets the root user password. | `root_password=toor` | 4, Nightly |
| `user_name` | Sets the user name.  Currently, only `root` or `live` are supported. If set to `root`, no user profile is created and `user_password` is ignored. | `user_name=live` | 4, Nightly |
| `user_password` | Sets the user password. | `user_password=evil` | 4, Nightly |
| `host_name` | Sets the system hostname. | `host_name=minios` | 4, Nightly |
| `default_target` | Sets the default systemd target. See [systemd targets](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/8/html/configuring_basic_system_settings/working-with-systemd-targets_configuring-basic-system-settings) for more information. | `default_target=graphical`<br>`default_target=multi-user`<br>`default_target=rescue` | 4, Nightly |
| `enable_services` | Enables specified systemd services at boot. | `enable_services=ssh,firewalld` | 4, Nightly |
| `disable_services` | Disables specified systemd services at boot. | `disable_services=docker` | 4, Nightly |
| `ssh_key` | Specifies the name of the SSH public key file located in the system folder on the boot media (alongside the `.sb` modules). Defaults to `authorized_keys`. | `ssh_key=my_public_keys` | 4, Nightly |
| `scripts` | Controls execution of scripts in the `minios/scripts` folder.  If scripts are present and this option is true (or omitted), they are executed alphabetically in interactive mode on tty2 after reaching the multi-user target (init 3). If the default target is graphical, switch to tty2 manually using <kbd>Ctrl</kbd>+<kbd>Alt</kbd>+<kbd>F2</kbd>. Setting this to `false` prevents script execution. | `scripts=true`<br>`scripts=false` | 4, Nightly |
| `cloud` | Enables cloud-init mode. | `cloud` | 4, Nightly |
| `hide_credentials` | Hides login credentials displayed as a hint in the console during startup. | `hide_credentials` | 4, Nightly |
| `autologin` | Enables or disables automatic login. Enabled by default. | `autologin=true`<br>`autologin=false` | 4, Nightly |
| `novirtres` | Disables automatic screen resolution changes in virtual machines. The default resolution in virtual machines is 1280x800. (Only applicable in the XFCE environment.) | `novirtres` | Nightly (XFCE only) |
| `virtres` | Sets the screen resolution in virtual machines (width x height).  (Only applicable in the XFCE environment.) | `virtres=1920x1080`<br>`virtres=1024x768` | Nightly (XFCE only) |

Separate commands with spaces. See the `man bootparam` reference pages for additional kernel parameters common to all Linux distributions.