#!/usr/bin/env python3

import os

input("Welcome to the BatarongOS ricer! This script installs the BatarongOS theme for Xfce for you. Press Enter to continue.\nNote: This script will install Xfce if you don't have it.")

if os.path.isfile(f"{os.getenv('XDG_CONFIG_HOME')}/fastfetch/config.jsonc"):
    fastfetchconf = input("This script will override your existing Fastfetch configuration. Are you sure you want to continue?\n")
    if fastfetchconf.lower() != "y":
        exit()

# Package manager detection
if os.path.isfile("/usr/bin/apt-get"):
    pm = "apt-get install -y"
elif os.path.isfile("/usr/bin/pacman"):
    pm = "pacman -S --noconfirm"
elif os.path.isfile("/usr/bin/apk"):
    pm = "apk add"
else:
    pm = input("\033[33mPackage manager is unknown, please input it (including install command)  manually:\033[0m ")

# Check if config.zip and themes.zip exists, and if not, download it.
if not os.path.isfile("./config.zip"):
    errno = os.system("wget https://github.com/rock3tsprocket/Batarong-Installer/raw/refs/heads/batrong/config.zip")
    if errno == 32512:
        print("GNU Wget was not found. Please install it and rerun the script.")
        exit(32512)
if not os.path.isfile("./themes.zip"):
    os.system("wget https://github.com/rock3tsprocket/Batarong-Installer/raw/refs/heads/batrong/themes.zip")
os.system("unzip ./themes.zip")

# Install packages
print("Installing packages...")

errno = os.system(f"sudo {pm} xfce4 xfce4-goodies lightdm lightdm-gtk-greeter thunar xfce4-terminal fastfetch")
if errno == 25600:
    pkgnotfound = input("\033[33mLooks like Fastfetch (or what the installer thinks is Fastfetch) isn't available for your distro. Would you like to install everything else and proceed? [y/N]\033[0m\n")
    if pkgnotfound.lower() != "y":
        print("Exiting...")
        exit(25600)
    os.system(f"sudo {pm} xfce4 xfce4-goodies thunar xfce4-terminal")

# Xfce and fastfetch config
print("Installing Xfce and fastfetch configuration from config.zip...")
errno = os.system(f"unzip config.zip -d {os.getenv('HOME')}")
if errno != 0:
    print("An error occured while extracting config.zip.")
    exit(errno)

# Downloading helper script then running it as root
errno = os.system("curl https://github.com/rock3tsprocket/Batarong-Installer/refs/heads/batrong/helper.py | sudo python3")
if errno != 1:
    print("\033[33mAn error has occured during the installation!\033[0m")
    exit(errno)

# Done!
print("Installation succeeded! Now you should be able to apply the Batarong theme in the Xfce settings (make sure to log into an Xfce session first)")
