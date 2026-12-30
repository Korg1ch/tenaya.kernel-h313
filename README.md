# x96q-lobotomy

<!-- Core & CI -->
[![Build](https://img.shields.io/github/actions/workflow/status/Korg1ch/x96q-lobotomy/build-kernel.yml?style=flat-square&label=build&labelColor=1D1B20)](https://github.com/Korg1ch/x96q-lobotomy/actions)
[![Release](https://img.shields.io/github/v/release/Korg1ch/x96q-lobotomy?include_prereleases&style=flat-square&label=release&labelColor=1D1B20&color=73DC91)](https://github.com/Korg1ch/x96q-lobotomy/releases)
[![Stars](https://img.shields.io/github/stars/Korg1ch/x96q-lobotomy?style=flat-square&labelColor=1D1B20&color=E0A96D)](https://github.com/Korg1ch/x96q-lobotomy/stargazers)
[![Last Commit](https://img.shields.io/github/last-commit/Korg1ch/x96q-lobotomy?style=flat-square&labelColor=1D1B20&color=6C9BCF)](https://github.com/Korg1ch/x96q-lobotomy/commits/main)
[![License](https://img.shields.io/badge/license-MIT_%2F_GPL--2.0-CCC2DC?style=flat-square&labelColor=1D1B20)](LICENSE)
[![Linux](https://img.shields.io/badge/Linux-4.9.170-3DDC84?style=flat-square&labelColor=1D1B20)](https://github.com/Korg1ch/x96q-lobotomy)
[![Arch](https://img.shields.io/badge/arch-arm64_%2F_AArch64-3DDC84?style=flat-square&labelColor=1D1B20)](https://github.com/Korg1ch/x96q-lobotomy)
[![Vermagic](https://img.shields.io/badge/vermagic-4.9.170_exact-73DC91?style=flat-square&labelColor=1D1B20)](https://github.com/Korg1ch/x96q-lobotomy)
[![Toolchain](https://img.shields.io/badge/toolchain-AOSP_GCC_4.9-6C9BCF?style=flat-square&labelColor=1D1B20)](#build)
[![CFlags](https://img.shields.io/badge/KCFLAGS--mcpu%3Dcortex--a53-6C9BCF?style=flat-square&labelColor=1D1B20)](#build)

<!-- SoC, Board & Clocks -->
[![SoC](https://img.shields.io/badge/SoC-Allwinner_H313-E0A96D?style=flat-square&labelColor=1D1B20)](https://github.com/Korg1ch/x96q-lobotomy)
[![Platform](https://img.shields.io/badge/platform-sun50iw9p1-E0A96D?style=flat-square&labelColor=1D1B20)](https://github.com/Korg1ch/x96q-lobotomy)
[![Compat](https://img.shields.io/badge/compatible-H616_silicon-E0A96D?style=flat-square&labelColor=1D1B20)](https://github.com/Korg1ch/x96q-lobotomy)
[![Board](https://img.shields.io/badge/tested-X96Q_%2F_ATOM--216AL-E0A96D?style=flat-square&labelColor=1D1B20)](https://github.com/Korg1ch/x96q-lobotomy)
[![ROM](https://img.shields.io/badge/Android-10_%2F_slimBOXtv-3DDC84?style=flat-square&labelColor=1D1B20)](https://github.com/Korg1ch/x96q-lobotomy)
[![Root](https://img.shields.io/badge/root-Magisk_ready-3DDC84?style=flat-square&labelColor=1D1B20)](#flashing--verification)
[![PMIC](https://img.shields.io/badge/PMIC-AXP1530-E0A96D?style=flat-square&labelColor=1D1B20)](#cpu--gpu-frequency-tables)
[![CPU](https://img.shields.io/badge/CPU-312--1512_MHz-FF7B72?style=flat-square&labelColor=1D1B20)](#cpu--gpu-frequency-tables)
[![BootGov](https://img.shields.io/badge/boot_gov-performance_%40_1344_MHz-FF7B72?style=flat-square&labelColor=1D1B20)](#cpu--gpu-frequency-tables)
[![GPU](https://img.shields.io/badge/Mali--G31_MP2-312--700_MHz-FF7B72?style=flat-square&labelColor=1D1B20)](#cpu--gpu-frequency-tables)
[![GPU_JS](https://img.shields.io/badge/Mali_JS_slice-16_ms-FF7B72?style=flat-square&labelColor=1D1B20)](#cpu--gpu-frequency-tables)
[![GPU_Poll](https://img.shields.io/badge/devfreq_poll-50_ms-FF7B72?style=flat-square&labelColor=1D1B20)](#cpu--gpu-frequency-tables)
[![CMA](https://img.shields.io/badge/CMA-192_MB_ready-FF7B72?style=flat-square&labelColor=1D1B20)](#recommended-u-boot-cma-bump-64m---192m)
[![SchedTune](https://img.shields.io/badge/EAS-SCHED__TUNE-FF7B72?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)

<!-- Hardware Fixes -->
[![EPHY](https://img.shields.io/badge/AC300_EPHY-0x1fb7_%2B_eFuse-73DC91?style=flat-square&labelColor=1D1B20)](#hardware-fixes-under-the-hood)
[![GMAC](https://img.shields.io/badge/sunxi--gmac-MDIO_rescan-73DC91?style=flat-square&labelColor=1D1B20)](#hardware-fixes-under-the-hood)
[![HDMI](https://img.shields.io/badge/HDMI-1080p60_bad--EDID_fallback-73DC91?style=flat-square&labelColor=1D1B20)](#hardware-fixes-under-the-hood)
[![PowerRail](https://img.shields.io/badge/dldo1_3.3V-safe_reboot-73DC91?style=flat-square&labelColor=1D1B20)](#hardware-fixes-under-the-hood)
[![Gamepad](https://img.shields.io/badge/xpad-1000Hz_defuzz-73DC91?style=flat-square&labelColor=1D1B20)](#stock-vs-x96q-lobotomy)
[![IR](https://img.shields.io/badge/IR_RX-%2Fdev%2Flirc0-73DC91?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)

<!-- Networking, Wi-Fi & Crypto -->
[![BBR](https://img.shields.io/badge/TCP-BBR_%2B_FQ__CODEL-6C9BCF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![TPROXY](https://img.shields.io/badge/netfilter-TPROXY_%2F_IP__SET-6C9BCF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![NFT](https://img.shields.io/badge/firewall-NF__TABLES_%2F_TTL-6C9BCF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Crypto](https://img.shields.io/badge/ARM64_CE-AES_%2F_SHA2_%2F_GHASH_%2F_CRC32-6C9BCF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![ChaCha](https://img.shields.io/badge/cipher-ChaCha20__NEON_%2F_Poly1305-6C9BCF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Ciphers](https://img.shields.io/badge/ciphers-Twofish_%2F_Serpent_%2F_Blowfish_%2F_Camellia_%2F_Cast6_%2F_Salsa20-6C9BCF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Hashes](https://img.shields.io/badge/hashes-SHA3_%2F_SHA512_%2F_Whirlpool_%2F_RIPEMD_%2F_Tiger-6C9BCF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Tunnels](https://img.shields.io/badge/tunnels-IPsec_ESP%2FAH_%2F_GRE_%2F_IPIP_%2F_L2TPv3_%2F_PPPoE_%2F_MPLS-6C9BCF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Proto](https://img.shields.io/badge/protocols-SCTP_%2F_DCCP_%2F_B.A.T.M.A.N._%2F_Open_vSwitch-6C9BCF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![QoS](https://img.shields.io/badge/QoS-HTB_%2F_TBF_%2F_netem_%2F_FQ__CODEL_%2F_13_TCP_CCs-6C9BCF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Modems](https://img.shields.io/badge/4G%2FLTE-QMI__WWAN_%2F_MBIM_%2F_CDC__NCM_%2F_CDC__ACM-6C9BCF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![HWSIM](https://img.shields.io/badge/Wi--Fi_Lab-mac80211__hwsim-6C9BCF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![RTL8821AU](https://img.shields.io/badge/Wi--Fi-8821au_(Monitor%2FAP)-6C9BCF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![RTL88x2BU](https://img.shields.io/badge/Wi--Fi-88x2bu_%2F_8821cu-6C9BCF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![InTreeWifi](https://img.shields.io/badge/Wi--Fi-ath9k_%2F_rt2800_%2F_mt7601u_%2F_brcmfmac-6C9BCF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![USB_GbE](https://img.shields.io/badge/USB_GbE-AX88179_%2F_RTL8152-6C9BCF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Bluetooth](https://img.shields.io/badge/Bluetooth-btusb_%2F_RFCOMM_%2F_HIDP_%2F_6LoWPAN-6C9BCF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)

<!-- RF, Pentest & Peripherals -->
[![BadUSB](https://img.shields.io/badge/USB_Gadget-ConfigFS_HID_(BadUSB)-D2A8FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![SDR](https://img.shields.io/badge/SDR-RTL--SDR_%2F_HackRF_%2F_Airspy-D2A8FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![NFC](https://img.shields.io/badge/NFC-PN533_%2F_Port100_%2F_NFCMRVL-D2A8FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![CAN](https://img.shields.io/badge/CAN_Bus-slcan_%2F_gs__usb_%2F_peak__usb_%2F_vcan-D2A8FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![iButton](https://img.shields.io/badge/1--Wire-DS2490_%2F_DS2482_%2F_iButton-D2A8FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Zigbee](https://img.shields.io/badge/IEEE_802.15.4-atusb_%2F_cc2520_%2F_mrf24j40-D2A8FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![USBSerial](https://img.shields.io/badge/USB--Serial-CP210x_%2F_FTDI_%2F_CH341_%2F_PL2303-D2A8FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![USBAudio](https://img.shields.io/badge/USB-Audio_%2F_UVC_%2F_UAS-D2A8FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)

<!-- Filesystems, Block & Containers -->
[![exFAT](https://img.shields.io/badge/FS-exFAT_%2F_NTFS_%2F_F2FS-A5D6FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![BTRFS](https://img.shields.io/badge/FS-BTRFS_%2F_XFS_%2F_HFS%2B-A5D6FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![NetFS](https://img.shields.io/badge/NetFS-CIFS_SMB3_%2F_NFSv4-A5D6FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Overlay](https://img.shields.io/badge/FS-OverlayFS_%2F_SquashFS-A5D6FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Block](https://img.shields.io/badge/Block-USB%2FIP_%2F_NBD_%2F_iSCSI-A5D6FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![LUKS](https://img.shields.io/badge/Encryption-LUKS_dm--crypt_%2F_eCryptFS-A5D6FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![ExoticFS](https://img.shields.io/badge/Exotic_FS-ISO9660_%2F_UDF_%2F_JFS_%2F_ReiserFS_%2F_NILFS2_%2F_9P_%2F_Ceph-A5D6FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Docker](https://img.shields.io/badge/Containers-Docker_%2F_K8s_IPVS_%2F_VXLAN_%2F_CRIU_%2F_LXC-A5D6FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Gamepads](https://img.shields.io/badge/HID-DualShock_%2F_Logitech_HID%2B%2B_%2F_xpad_FF_%2F_uinput-A5D6FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Binfmt](https://img.shields.io/badge/exec-binfmt__misc-A5D6FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Modules](https://img.shields.io/badge/loadable_.ko-250%2B_modules-A5D6FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)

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
