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

| **Parameter** | **Description** | **Example Usage** |
| ------- | -------- | ------ |
| from= | Load MiniOS data from a specified directory, device, or even an ISO file. | from=/minios/<br>from=/Downloads/minios.iso<br>from=http://domain.com/minios.iso<br>from=/dev/sr0/minios<br>from=/dev/disk/by-label/MyFlash/minios<br>from=askdisk<br>from=askdisk/customdir |
| load= | Enable loading of certain .sb modules specified as a regular expression. | load=00-core<br>load=core,minios,kernel,firmware<br>load=00,01,02<br>load=00-03 |
| noload= | Disable loading of certain .sb modules specified as a regular expression. | noload=05-xfce-apps<br>noload=xfce-apps,firefox<br>noload=05,06<br>noload=04-06 |
| nosound | Disable sound at startup (used only in the Fluxbox environment variant). | nosound |
| perchdir= | Select a profile or perform an action with a profile. Can take as a value the profile number or the values resume (resume previous session), new (start new session), ask (select session at startup). If the perchdir option is missing, the loading will be performed in "clean" mode. | perchdir=1<br>perchdir=resume<br>perchdir=new<br>perchdir=ask<br>perchdir=/dev/sda1/changes<br>perchdir=/dev/disk/by-label/MyFlash/changes<br>perchdir=askdisk<br>perchdir=askdisk/customdir |
| perchsize= | The size of the DynFileFS virtual file system, which is used to store data on non-Linux file systems such as FAT32 and NTFS. By default, a 16 GB file system is created. If your disk is smaller, you should specify the required size in MB in the bootloader configuration file. | perchsize=4000<br>perchsize=32000 |
| dynfilefs | Force DynFileFS permanent change files even on Linux filesystems. | dynfilefs |
| toram | Activate the copy to RAM function. | toram |
| text | Disable X startup and remain only in text console. | text |
| debug | Enable debugging when starting MiniOS. | debug |
| nozram | Disable zram swap. | nozram |
| zramsize= | Specify zram swap size in MB. | zramsize=512<br>zramsize=2048 |
| zramcomp= | Specify zram compression type. For Debian 12, the available options are: lzo lzo-rle lz4 lz4hc zstd, default is lzo-rle. | zramcomp=lzo<br>zramcomp=lz4 |
| root\_password= | Root user password. | root\_password=toor |
| user\_name= | User name. If you specify the user name <strong>root</strong>, then the user profile will not be created, the **user\_password** parameter will be ignored. In the current version, this parameter can be equal to either <strong>root</strong> or <strong>live</strong>. | user\_name=live |
| user\_password= | User password. | user\_password=evil |
| host\_name= | System host name. | host\_name=minios |
| default\_target= | Systemd target. You can learn more about systemd targets [here](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/8/html/configuring_basic_system_settings/working-with-systemd-targets_configuring-basic-system-settings). | default\_target=graphical<br>default\_target=multi-user<br>default\_target=rescue |
| enable\_services= | Enable services at boot. | enable\_services=ssh,firewalld |
| disable\_services= | Disable services at boot. | disable\_services=docker |
| ssh\_key= | Name of the ssh public key file that must be located in the system folder on the media (along with the main .sb modules). By default, the system looks for a file named <strong>authorized_keys</strong>. | ssh_key=my_public_keys |
| scripts= | Scripts are launched when reaching multi-user target (init 3). To run scripts, they must be located in the minios/scripts folder. The scripts variable can be equal to true or false. By default, when scripts are found in the specified folder, the system launches scripts in alphabetical order in interactive mode on tty2. If the default target is graphical, the desktop environment is started, you must manually switch to tty2 with <kbd>Ctrl</kbd>+<kbd>Alt</kbd>+<kbd>F2</kbd> to observe the script execution. With scripts=false, scripts are not loaded even if they are located in the scripts folder. | scripts=true<br>scripts=false |
| cloud | Special mode for running as a cloud-init host. | cloud |
| hide_credentials | Hide credentials displayed as a hint in the console when starting the system. | hide_credentials |
| autologin= | Enable/disable automatic login to the system. Enabled by default.| autologin=true<br>autologin=false |

Separate commands with spaces. See the `man bootparam` reference pages for additional kernel parameters common to all Linux distributions.