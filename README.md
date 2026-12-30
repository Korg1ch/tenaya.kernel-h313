# x96q-lobotomy

[![Kernel](https://img.shields.io/badge/Linux-4.9.170_arm64-3DDC84?style=flat-square&labelColor=1D1B20)](https://github.com/Korg1ch/x96q-lobotomy)
[![SoC](https://img.shields.io/badge/Allwinner-H313_(sun50iw9p1)-73DC91?style=flat-square&labelColor=1D1B20)](https://github.com/Korg1ch/x96q-lobotomy)
[![License](https://img.shields.io/badge/license-MIT_%2F_GPL--2.0-CCC2DC?style=flat-square&labelColor=1D1B20)](LICENSE)

Custom Linux `4.9.170` (`arm64`) kernel for **Allwinner H313 (`sun50iw9p1`)** Android 10 TV boxes (tested on **X96Q / ATOM-216AL** with `slimBOXtv` + Magisk, stock `4.9.170` vermagic preserved).

Built with AOSP GCC 4.9 (`-mcpu=cortex-a53`) from `orangepi-xunlong/linux-orangepi` (`orange-pi-4.9-sun50iw9`) with stock Allwinner H313 hardware fixes, unlocked CPU/GPU frequency tables, and full desktop/hardware/pentest driver stack.

## Key Changes

### Hardware & Display Fixes
- **AC300 internal 100M EPHY (`eth0`):** Official Allwinner H313 `sunxi-ephy.c` (`0x1fb7` clock gating, `0xa819`, eFuse `ephy_cali`) + `sunxi-gmac.c` MDIO rescan and `0xc0000000` skip.
- **HDMI bad-EDID fallback (`1080p60`):** Restored stock Allwinner `hdmi_basic_mode_tbl` in `hdmi_core.c` so monitors with broken EDID checksums still negotiate `1920x1080@60`.
- **Board power safety:** Reverted Orange Pi Linux-only `yt8511_config_out_125m` / `psci.c` / `dev_fb.c` hacks and kept `vmmc` regulator alive on shutdown (`axp1530-dldo1` is shared with the board 3.3V rail on X96Q).
- **1000Hz gamepad fix:** Raised `xpad.c` stick fuzz/flat (`16/128` -> `1536/512`) so high-polling controllers do not flood Android `InputDispatcher`.

### Performance & Clocks
- **CPU (`cpufreq-dt`):** Extended OPP table with `312 MHz` underclock (`880 mV`) and safe `1416 MHz` (`1150 mV`) / `1512 MHz` (`1180 mV`) steps. Boots safely capped at `1344 MHz` with `performance` governor for fast Android startup; post-boot switches to `interactive` (`312-1344 MHz`), with `1416/1512 MHz` selectable via sysfs / SmartPack-Kernel Manager.
- **GPU (Mali-G31 MP2):** Unlocked `312 / 408 / 504 / 540 / 576 / 600 / 648 / 700 MHz` devfreq steps, reduced polling to `50 ms` and `DEFAULT_JS_SCHEDULING_PERIOD_NS` to `16 ms`.
- **ARM64 Crypto & Networking:** Hardware `AES-CE`, `SHA2-CE`, `GHASH-CE`, `CRC32`, `ChaCha20`, `BBR` + `FQ_CODEL`, `TPROXY` / `IP_SET` / `NF_TABLES` / `TTL` (ready for Xray / VLESS-Reality), `SCHED_TUNE` (`top-app` boost).

### Drivers & Subsystems
- **USB Wi-Fi (out-of-tree `.ko`):** `8821au` (TP-Link Archer T2U Plus, 2.4/5 GHz + monitor/AP mode), `88x2bu`, `8821cu`, plus in-tree `ath9k_htc`, `rt2800usb`, `mt7601u`, `rtl8187`, `rtl8xxxu`, `brcmfmac`.
- **USB Ethernet & Bluetooth:** `ax88179_178a` (ASIX USB 3.0 Gigabit), `r8152`, `cdc_ether`, `rndis_host`, `btusb` + `RFCOMM`/`HIDP`/`BNEP`/`6LOWPAN`.
- **RF / Hardware / NetHunter:** Built-in IR receiver (`/dev/lirc0` via `sunxi-ir-rx`), `USB_CONFIGFS_F_HID` (BadUSB), `NFC` (`pn533_usb`, `port100`, `nfcmrvl_usb`), `W1` iButton (`ds2490`, `ds2482`, `w1-gpio`), `CAN` (`slcan`, `gs_usb`, `peak_usb`, `vcan`), `SDR` (`rtl2832_sdr`, `hackrf`, `airspy`, `msi2500`), `IEEE802154` (`atusb`, `cc2520`, `mrf24j40`), `USB-Serial`, `snd-usb-audio`, `UVC`, `UAS`.
- **Filesystems & Containers:** `exFAT` (out-of-tree `exfat.ko`), `NTFS`, `BTRFS`, `XFS`, `HFS+`, `F2FS`, `CIFS/SMB3`, `NFSv4`, `OverlayFS`, `SquashFS`, `USB/IP`, `NBD`, `iSCSI`, full Docker/LXC namespaces + cgroups + `binfmt_misc`.

## Structure

- `lobotomy.config` — kernel config fragment merged onto `sun50iw9p1smp_android_defconfig`
- `scripts/apply_patches.py` — automated source patcher (idempotent)
- `scripts/sunxi-ephy-official.c` — official Allwinner H313 AC300 EPHY driver
- `.github/workflows/build-kernel.yml` — CI build for `Image` + all in-tree and out-of-tree `.ko` modules

## Build

### GitHub Actions
Trigger `.github/workflows/build-kernel.yml` (`workflow_dispatch`). Artifacts include `Image` and all loadable `.ko` modules (`8821au.ko`, `88x2bu.ko`, `8821cu.ko`, `exfat.ko`, plus in-tree extras).

### Local Build (Debian / WSL)
```bash
export ARCH=arm64
export CROSS_COMPILE="ccache /root/aosp-gcc49/bin/aarch64-linux-android-"
export KCFLAGS="-mcpu=cortex-a53"

python3 scripts/apply_patches.py /path/to/ksrc
cd /path/to/ksrc
scripts/kconfig/merge_config.sh -m .config /path/to/lobotomy.config
make olddefconfig
make -j$(nproc) Image
```

## Flashing (Magisk `magiskboot`)

Repack `Image` into a backup of your stock `boot.img` so the existing Magisk ramdisk and DTB stay intact:

```sh
/data/adb/magisk/magiskboot unpack stock_boot.img
cp Image kernel
/data/adb/magisk/magiskboot repack stock_boot.img boot_new.img
dd if=boot_new.img of=/dev/block/mmcblk0p3 bs=4M
sync
```

Always keep a verified copy of `stock_boot.img` before flashing.

### Recommended U-Boot CMA Bump (`64M` -> `192M`)

Stock H313 firmware allocates `cma=64M`, which is tight for 1080p/4K hardware decode + Mali-G31 buffers. Raising `cma=192M` in the U-Boot `env` partition (with recalculated CRC32) eliminates video buffer starvation without touching Android heap.

## License

Build scripts, config fragments, and documentation are licensed under the **MIT License** ([LICENSE](LICENSE)). Linux kernel driver sources (`scripts/sunxi-ephy-official.c`) remain under **GPL-2.0**.
