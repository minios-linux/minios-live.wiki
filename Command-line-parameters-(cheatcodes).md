### This article is relevant for scripts version 2.1.
Boot parameters (also known as cheatcodes) are used to affect the boot process of MiniOS. Some of them are common for all Linuxes, others are specific for MiniOS only. You can use them to disable desired kind of hardware detection, to start MiniOS from hard drive, etc. To use cheatcodes with syslinux, press `Esc` key to activate boot menu during MiniOS startup as usual, and when you see the boot menu, press `Tab`, edit the boot parameters, then press Enter. For grub, press `E` to edit, then `F10` to boot. A command line will appear at the bottom of the screen, which you can edit or add new boot parameters at the end. Some grub options cannot be changed interactively. To change them, edit `boot/grub/grub.cfg`.

|Cheatcode    |Meaning	    |Example      |
| ----------- | ----------- | ----------- |
|from=|Load MiniOS data from specified directory or even from an ISO file.|from=/minios/
|||from=/Downloads/minios.iso
|||from=http://domain.com/minios.iso
|noload=|Disable loading of particular .sb modules specify as regular expression.|noload=04-xfce-apps
|||noload=xfce-apps\|browser
|||noload=04\|05
|nosound|Mute sound on startup.|nosound
|toram|Activate Copy to RAM feature.|minios.flags=toram
|perch|Activate Persistent Changes feature.|minios.flags=toram,perch
|text|Disable starting of X and stay in textmode console only.|text
|debug|Enable MiniOS startup debugging.|debug
|root_password=|Root password.|root_password=toor|
|user_name=|User name. If you specify the username **root**, then the user profile will not be created, the **user_password** parameter will be ignored.|user_name=live|
|user_password=|User password.|user_password=evil|
|host_name=|Hostname of the system.|host_name=minios|
|default_target=|Target of systemd. You can read more about the systemd targets [here](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/8/html/configuring_basic_system_settings/working-with-systemd-targets_configuring-basic-system-settings).|default_target=graphical
|||default_target=multi-user|
|||default_target=emergency|
|enable_services=|Enable services on boot.|enable_services=ssh,firewalld|
|disable_services=|Disable services on boot.|disable_services=docker|
|ssh_key=|The name of the ssh public key file, which should be located in the system folder on the media (along with the main .sb modules). By default, the system looks for a file named **authorized_keys**.|ssh_key=my_public_keys|
|scripts=|Scripts are run when the multi-user target (init 3) is reached. To run scripts, they must be located in the minios/scripts folder. The scripts variable can be set to interactive, background, or false. By default, when scripts are found in the specified folder, the system only boots up to the multi-user target, after which it interactively runs the scripts in alphabetical order. With scripts=background, the system boots as usual, scripts are executed in the background. When scripts=false, scripts are not loaded, even if they are located in the scripts folder.|scripts=interactive|
|||scripts=background|
|||scripts=false|
|cloud|Special mode to run as a cloud-init host.|cloud|
|hide_credentials|Hide credentials displayed as a prompt in the console at system startup.|hide_credentials|

Separate commands by space. See manual pages man bootparam for more cheatcodes common for all Linuxes.