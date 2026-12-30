# x96q-lobotomy

[![Build](https://img.shields.io/github/actions/workflow/status/Korg1ch/x96q-lobotomy/build-kernel.yml?style=flat-square&label=build&labelColor=1D1B20)](https://github.com/Korg1ch/x96q-lobotomy/actions)
[![Release](https://img.shields.io/github/v/release/Korg1ch/x96q-lobotomy?include_prereleases&style=flat-square&label=release&labelColor=1D1B20&color=73DC91)](https://github.com/Korg1ch/x96q-lobotomy/releases)
[![Kernel](https://img.shields.io/badge/Linux-4.9.170_arm64-3DDC84?style=flat-square&labelColor=1D1B20)](https://github.com/Korg1ch/x96q-lobotomy)
[![SoC](https://img.shields.io/badge/Allwinner-H313_%2F_sun50iw9p1-73DC91?style=flat-square&labelColor=1D1B20)](https://github.com/Korg1ch/x96q-lobotomy)
[![CPU](https://img.shields.io/badge/CPU-312--1512_MHz-E0A96D?style=flat-square&labelColor=1D1B20)](#cpu--gpu-frequency-tables)
[![GPU](https://img.shields.io/badge/Mali--G31-312--700_MHz-E0A96D?style=flat-square&labelColor=1D1B20)](#cpu--gpu-frequency-tables)
[![Toolchain](https://img.shields.io/badge/toolchain-AOSP_GCC_4.9-6C9BCF?style=flat-square&labelColor=1D1B20)](#build)
[![License](https://img.shields.io/badge/license-MIT_%2F_GPL--2.0-CCC2DC?style=flat-square&labelColor=1D1B20)](LICENSE)

Full-featured custom Linux `4.9.170` (`arm64`) kernel for **Allwinner H313 (`sun50iw9p1`)** Android 10 TV boxes. Built and verified on **X96Q / ATOM-216AL** (2/16 GB, `slimBOXtv` + Magisk) while preserving the exact stock `4.9.170` vermagic so vendor modules (`mali_kbase.ko`, `xr819`, etc.) load cleanly alongside newly compiled drivers.

Compiled with **AOSP GCC 4.9** (`-mcpu=cortex-a53`) on top of `orangepi-xunlong/linux-orangepi` (`orange-pi-4.9-sun50iw9`) with stock Allwinner H313 board fixes, unlocked CPU/GPU OPP tables, and a desktop/RF/NetHunter/container driver stack.

---

## Stock vs x96q-lobotomy

| Subsystem | Stock Android H313 | x96q-lobotomy |
|---|---|---|
| **CPU frequencies** | `480 – 1344 MHz` | `312 – 1512 MHz` (boots safely capped at `1344 MHz`, `performance` during boot) |
| **GPU (Mali-G31 MP2)** | `504 – 600 MHz`, `100 ms` poll / `100 ms` JS slice | `312 – 700 MHz`, `50 ms` poll / `16 ms` JS slice |
| **Wired LAN (`eth0`)** | AC300 internal 100M EPHY | Official Allwinner H313 `sunxi-ephy.c` (`0x1fb7` + eFuse cali) + GMAC MDIO rescan |
| **HDMI (bad EDID)** | Drops to 720p on broken EDID checksums | Restored `hdmi_basic_mode_tbl` fallback -> native `1920x1080@60` |
| **Networking & Crypto** | Stock cubic, minimal netfilter | `BBR` + `FQ_CODEL`, `TPROXY` / `IP_SET` / `NF_TABLES` / `TTL`, ARM64 `AES/SHA2/GHASH/CRC32/ChaCha20` |
| **USB Wi-Fi / GbE** | Built-in `xr819` only | Out-of-tree `8821au` (monitor/AP), `88x2bu`, `8821cu` + `ax88179_178a` USB 3.0 GbE + `r8152` + `ath9k_htc`/`rt2800usb`/`mt7601u` |
| **Hardware / RF / Pentest** | Stripped | `/dev/lirc0` IR RX, `USB_CONFIGFS_F_HID` (BadUSB), `NFC`, `W1` iButton, `CAN`, `SDR`, `IEEE802154`, `USB-BT`, `USB-Serial`, `UVC`, `UAS` |
| **Filesystems & Containers** | ext4 / vfat | `exFAT`, `NTFS`, `BTRFS`, `XFS`, `HFS+`, `F2FS`, `CIFS/SMB3`, `NFSv4`, `OverlayFS`, `SquashFS`, `USB/IP`, `NBD`, `iSCSI`, Docker/LXC + `binfmt_misc` |
| **1000 Hz Gamepads** | Stick jitter floods Android `InputDispatcher` | `xpad.c` stick `fuzz 16 -> 1536`, `flat 128 -> 512` |

---

## Hardware Fixes Under the Hood

- **AC300 internal 100M EPHY (`eth0`):** Community Orange Pi trees write `0x1f37` instead of `0x1fb7` and omit H313 eFuse calibration (`ephy_cali`), leaving `eth0` stuck in `NO-CARRIER`. Replaced with the official Allwinner H313 `sunxi-ephy.c` (`0x1fb7` clock gating, `0xa819`, eFuse cali) plus `sunxi-gmac.c` MDIO rescan and `0xc0000000` phantom PHY skip.
- **HDMI bad-EDID `1080p60` fallback:** Restored the stock Allwinner `hdmi_basic_mode_tbl` fallback in `hdmi_core.c` when `!core->mode.edid_done`, so displays with factory-broken EDID checksums still negotiate `1920x1080@60`.
- **Board power rail & reboot safety:** Reverted Orange Pi Linux-only hacks (`yt8511_config_out_125m` in `phy_device.c`, commented `pm_power_off` in `psci.c`, commented `sunxi_fb_cursor` in `dev_fb.c`). Kept `vmmc` regulator enabled during shutdown because `axp1530-dldo1` (`3.3V`) is shared with the board's main 3.3V rail on X96Q.
- **Exact `4.9.170` vermagic:** Generates an empty `.scmversion` so out-of-tree and stock vendor `.ko` modules match without `vermagic` mismatch.

---

## CPU & GPU Frequency Tables

### CPU (`cpufreq-dt`, `axp1530-dcdc2`)

Extended OPPs are injected inside `drivers/cpufreq/cpufreq-dt.c` **after** `dev_pm_opp_of_cpumask_add_table()` succeeds, avoiding early-probe breakage. Boot starts with `CONFIG_CPU_FREQ_DEFAULT_GOV_PERFORMANCE=y` capped at `1344 MHz` (`policy->max = 1344000`) for fast, safe Android startup; `1416` and `1512 MHz` remain selectable via sysfs or SmartPack-Kernel Manager.

| Frequency | Voltage | Notes |
|---|---|---|
| `312 MHz` | `880 mV` | Added underclock for cool idle |
| `480 – 1344 MHz` | Stock eFuse OPP | Default boot ceiling (`1344 MHz @ 1.12V`) |
| `1416 MHz` | `1150 mV` | Added mild OC (H616 silicon clock) |
| `1512 MHz` | `1180 mV` | Added OC (within `axp1530-dcdc2` `1.54V` limit) |

### GPU (Mali-G31 MP2, `mali_kbase_devfreq.c`)

Unlocked steps: `312 / 408 / 504 / 540 / 576 / 600 / 648 / 700 MHz`, devfreq polling reduced `100 ms -> 50 ms`, `DEFAULT_JS_SCHEDULING_PERIOD_NS` reduced `100 ms -> 16 ms`.

> [!WARNING]
> On X96Q boards with `gpu dvfs_status = <0x00>`, `axp1530-dcdc1` is fixed at `0.96V`. Keep daily max at `600 MHz` for rock-solid stability and test `648 / 700 MHz` manually per silicon bin.

---

## Driver & Subsystem Matrix

| Category | Included Drivers / Features |
|---|---|
| **USB Wi-Fi (out-of-tree `.ko`)** | `8821au.ko` (TP-Link Archer T2U Plus, 2.4/5 GHz VHT + `monitor` / `AP` / `IBSS` / `P2P`), `88x2bu.ko`, `8821cu.ko` |
| **USB Wi-Fi (in-tree)** | `ath9k_htc`, `rt2800usb`, `mt7601u`, `rtl8187`, `rtl8xxxu`, `brcmfmac` |
| **USB Ethernet & Bluetooth** | `ax88179_178a` (ASIX USB 3.0 Gigabit), `r8152`, `cdc_ether`, `rndis_host`, `btusb` + `RFCOMM` / `HIDP` / `BNEP` / `6LOWPAN` |
| **RF / Hardware / NetHunter** | Built-in IR RX (`/dev/lirc0` via `sunxi-ir-rx`), `USB_CONFIGFS_F_HID` (BadUSB), `NFC` (`pn533_usb`, `port100`, `nfcmrvl_usb`), `W1` iButton (`ds2490`, `ds2482`, `w1-gpio`, `w1_smem`), `CAN` (`slcan`, `gs_usb`, `peak_usb`, `vcan`), `SDR` (`rtl2832_sdr`, `hackrf`, `airspy`, `msi2500`), `IEEE802154` (`atusb`, `cc2520`, `mrf24j40`) |
| **USB Peripherals & Audio** | `usbserial` (`cp210x`, `ftdi_sio`, `ch341`, `pl2303`), `snd-usb-audio`, `uvcvideo`, `uas`, `xpad` (1000 Hz fix) |
| **Filesystems & Block** | `exfat.ko` (out-of-tree), `NTFS`, `BTRFS`, `XFS`, `HFS+`, `F2FS`, `CIFS/SMB3`, `NFSv4`, `OverlayFS`, `SquashFS`, `USB/IP`, `NBD`, `iSCSI` |
| **Containers & Proxy Stack** | Full Docker/LXC namespaces & cgroups, `binfmt_misc`, `SCHED_TUNE`, `TPROXY`, `IP_SET`, `NF_TABLES`, `XT_HL` (TTL), `BBR`, `FQ_CODEL` |

---

## Repository Layout

- `lobotomy.config` — kernel config fragment merged onto `sun50iw9p1smp_android_defconfig`
- `scripts/apply_patches.py` — idempotent source patcher (`xpad`, `sunxi-ephy`, `sunxi-gmac`, `hdmi_core`, `cpufreq-dt`, `mali_kbase_devfreq`, Orange Pi reverts, `.scmversion`)
- `scripts/sunxi-ephy-official.c` — official Allwinner H313 AC300 EPHY driver
- `.github/workflows/build-kernel.yml` — automated CI pipeline building `Image` + all in-tree and out-of-tree `.ko` modules

---

## Build

### GitHub Actions
Push to `main` or trigger `.github/workflows/build-kernel.yml` (`workflow_dispatch`). The workflow publishes `x96q-lobotomy-4.9.170.tar.gz` containing `Image` and all loadable `.ko` modules.

### Local Build (Debian / Ubuntu / WSL)
Requires AOSP GCC 4.9 (`aarch64-linux-android-`), `bc`, `bison`, `flex`, `libssl-dev`, `libelf-dev`, `dtc`, `python3` (with `/usr/bin/python -> python3`), and `ccache`.

```bash
git clone --depth=1 -b orange-pi-4.9-sun50iw9 https://github.com/orangepi-xunlong/linux-orangepi.git ksrc
python3 scripts/apply_patches.py ksrc

cd ksrc
export ARCH=arm64
export CROSS_COMPILE="ccache /path/to/aosp-gcc49/bin/aarch64-linux-android-"
export KCFLAGS="-mcpu=cortex-a53"

make sun50iw9p1smp_android_defconfig
scripts/kconfig/merge_config.sh -m .config ../lobotomy.config
make olddefconfig
make -j$(nproc) Image
```

---

## Flashing & Verification

> [!CAUTION]
> Always pull and keep a verified backup of your stock `boot` partition (`/dev/block/mmcblk0p3`) before flashing.

Repack `Image` into your existing `stock_boot.img` with Magisk's `magiskboot` so the ramdisk, Magisk patches, and board DTB remain untouched:

```sh
/data/adb/magisk/magiskboot unpack stock_boot.img
cp Image kernel
/data/adb/magisk/magiskboot repack stock_boot.img boot_new.img
dd if=boot_new.img of=/dev/block/mmcblk0p3 bs=4M
sync
```

Post-boot one-liner check (run as root on the box):

```sh
uname -a && cat /sys/devices/system/cpu/cpufreq/policy0/scaling_available_frequencies && cat /sys/class/devfreq/gpu/available_frequencies && grep CmaTotal /proc/meminfo && ip -4 addr show eth0 | grep inet
```

### Recommended U-Boot CMA Bump (`64M` -> `192M`)

Stock H313 firmware ships with `cma=64M`, which is tight for 1080p/4K hardware video decode and Mali-G31 buffers. Raising `cma=192M` in the U-Boot `env` partition (`/dev/block/mmcblk0p2`, with recalculated CRC32) eliminates video buffer starvation without shrinking Android heap.

---

## License

Build scripts, config fragments, and documentation are licensed under the **MIT License** ([LICENSE](LICENSE)). Linux kernel driver sources (`scripts/sunxi-ephy-official.c`) remain under **GPL-2.0**.
