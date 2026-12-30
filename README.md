# x96q-lobotomy

<!-- Core & CI -->
[![Build](https://img.shields.io/github/actions/workflow/status/Korg1ch/x96q-lobotomy/build-kernel.yml?style=flat-square&label=build&labelColor=1D1B20)](https://github.com/Korg1ch/x96q-lobotomy/actions)
[![Release](https://img.shields.io/github/v/release/Korg1ch/x96q-lobotomy?include_prereleases&style=flat-square&label=release&labelColor=1D1B20&color=73DC91)](https://github.com/Korg1ch/x96q-lobotomy/releases)
[![Linux](https://img.shields.io/badge/Linux-4.9.170_arm64-3DDC84?style=flat-square&labelColor=1D1B20)](https://github.com/Korg1ch/x96q-lobotomy)
[![SoC](https://img.shields.io/badge/Allwinner-H313_%2F_sun50iw9p1-73DC91?style=flat-square&labelColor=1D1B20)](https://github.com/Korg1ch/x96q-lobotomy)
[![CPU](https://img.shields.io/badge/CPU-312--1512_MHz-FF7B72?style=flat-square&labelColor=1D1B20)](#cpu--gpu-frequency-tables)
[![GPU](https://img.shields.io/badge/Mali--G31-312--700_MHz-FF7B72?style=flat-square&labelColor=1D1B20)](#cpu--gpu-frequency-tables)
[![Toolchain](https://img.shields.io/badge/toolchain-AOSP_GCC_4.9-6C9BCF?style=flat-square&labelColor=1D1B20)](#build)
[![License](https://img.shields.io/badge/license-MIT_%2F_GPL--2.0-CCC2DC?style=flat-square&labelColor=1D1B20)](LICENSE)

<details>
<summary><b>Full subsystem badge wall (all enabled drivers, protocols, crypto & FS)</b></summary>

[![Arch](https://img.shields.io/badge/arch-arm64_%2F_AArch64-3DDC84?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Vermagic](https://img.shields.io/badge/vermagic-4.9.170_exact-73DC91?style=flat-square&labelColor=1D1B20)](#hardware-fixes-under-the-hood)
[![CFlags](https://img.shields.io/badge/KCFLAGS--mcpu%3Dcortex--a53-6C9BCF?style=flat-square&labelColor=1D1B20)](#build)
[![Board](https://img.shields.io/badge/tested-X96Q_%2F_ATOM--216AL-E0A96D?style=flat-square&labelColor=1D1B20)](#hardware-compatibility--unbrick)
[![PMIC](https://img.shields.io/badge/PMIC-AXP1530-E0A96D?style=flat-square&labelColor=1D1B20)](#cpu--gpu-frequency-tables)
[![BootGov](https://img.shields.io/badge/boot_gov-performance_%40_1344_MHz-FF7B72?style=flat-square&labelColor=1D1B20)](#cpu--gpu-frequency-tables)
[![GPU_JS](https://img.shields.io/badge/Mali_JS_slice-16_ms-FF7B72?style=flat-square&labelColor=1D1B20)](#cpu--gpu-frequency-tables)
[![GPU_Poll](https://img.shields.io/badge/devfreq_poll-50_ms-FF7B72?style=flat-square&labelColor=1D1B20)](#cpu--gpu-frequency-tables)
[![CMA](https://img.shields.io/badge/CMA-192_MB_script-FF7B72?style=flat-square&labelColor=1D1B20)](#u-boot-cma-bump-64m---192m)
[![SchedTune](https://img.shields.io/badge/EAS-SCHED__TUNE-FF7B72?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![EPHY](https://img.shields.io/badge/AC300_EPHY-0x1fb7_%2B_eFuse-73DC91?style=flat-square&labelColor=1D1B20)](#hardware-fixes-under-the-hood)
[![GMAC](https://img.shields.io/badge/sunxi--gmac-MDIO_rescan-73DC91?style=flat-square&labelColor=1D1B20)](#hardware-fixes-under-the-hood)
[![HDMI](https://img.shields.io/badge/HDMI-1080p60_bad--EDID_fallback-73DC91?style=flat-square&labelColor=1D1B20)](#hardware-fixes-under-the-hood)
[![PowerRail](https://img.shields.io/badge/dldo1_3.3V-safe_reboot-73DC91?style=flat-square&labelColor=1D1B20)](#hardware-fixes-under-the-hood)
[![Gamepad](https://img.shields.io/badge/xpad-1000Hz_defuzz_%2B_FF-73DC91?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![IR](https://img.shields.io/badge/IR_RX-%2Fdev%2Flirc0-73DC91?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![BBR](https://img.shields.io/badge/TCP-BBR_%2B_FQ__CODEL_%2B_13_CCs-6C9BCF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![TPROXY](https://img.shields.io/badge/netfilter-TPROXY_%2F_IP__SET_%2F_NF__TABLES-6C9BCF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Crypto](https://img.shields.io/badge/ARM64_CE-AES_%2F_SHA2_%2F_GHASH_%2F_CRC32-6C9BCF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Ciphers](https://img.shields.io/badge/ciphers-ChaCha20_%2F_Twofish_%2F_Serpent_%2F_Blowfish_%2F_Camellia-6C9BCF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Hashes](https://img.shields.io/badge/hashes-SHA3_%2F_SHA512_%2F_Whirlpool_%2F_RIPEMD_%2F_Poly1305-6C9BCF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Tunnels](https://img.shields.io/badge/tunnels-IPsec_%2F_GRE_%2F_IPIP_%2F_L2TPv3_%2F_PPPoE_%2F_MPLS-6C9BCF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Proto](https://img.shields.io/badge/protocols-SCTP_%2F_DCCP_%2F_B.A.T.M.A.N._%2F_OVS_%2F_ATALK_%2F_IPX_%2F_DECnet-6C9BCF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![HAM](https://img.shields.io/badge/HAM_Radio-AX.25_%2F_NETROM_%2F_ROSE_%2F_MKISS-D2A8FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![RTL8821AU](https://img.shields.io/badge/Wi--Fi-8821au_%2F_88x2bu_%2F_8821cu_%2F_ath9k_%2F_rt2800_%2F_mt7601u-6C9BCF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![HWSIM](https://img.shields.io/badge/Wi--Fi_Lab-mac80211__hwsim-6C9BCF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![USB_GbE](https://img.shields.io/badge/USB_LAN-AX88179_%2F_RTL8152_%2F_SMSC_%2F_LAN78xx_%2F_DM9601-6C9BCF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Modems](https://img.shields.io/badge/4G%2FLTE-QMI__WWAN_%2F_MBIM_%2F_CDC__NCM_%2F_CDC__ACM-6C9BCF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Bluetooth](https://img.shields.io/badge/Bluetooth-btusb_%2F_hci__uart_%2F_btsdio_%2F_6LoWPAN-6C9BCF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Gadget](https://img.shields.io/badge/USB_Gadget-BadUSB_HID_%2F_MassStorage_%2F_MIDI_%2F_UVC_%2F_ECM_%2F_RNDIS-D2A8FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![SDR](https://img.shields.io/badge/SDR_%2F_DVB-RTL--SDR_%2F_HackRF_%2F_Airspy_%2F_EasyCAP_VHS-D2A8FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![NFC](https://img.shields.io/badge/RF_%2F_Bus-NFC_%2F_CAN_%2F_1--Wire_iButton_%2F_IEEE_802.15.4-D2A8FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Audio](https://img.shields.io/badge/Audio_%2F_MIDI-USB_Audio_%2F_RawMIDI_%2F_CAIAQ_%2F_Line6-D2A8FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![MemeUSB](https://img.shields.io/badge/Meme_USB-TranceVibrator_%2F_LegoTower_%2F_7--Seg_%2F_usblp-D2A8FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![NTP](https://img.shields.io/badge/Stratum--1_NTP-1PPS_GPIO_%2F_PTP_1588-D2A8FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Storage](https://img.shields.io/badge/Storage-RAID0%2F1%2F10%2F456_%2F_LTO_Tape_%2F_CD%2FDVD_%2F_LUKS_dm--crypt-A5D6FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![FS](https://img.shields.io/badge/FS-exFAT_%2F_NTFS_%2F_BTRFS_%2F_XFS_%2F_HFS%2B_%2F_F2FS_%2F_ZFS--free-A5D6FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![GraveyardFS](https://img.shields.io/badge/Retro_%2F_Cluster_FS-Amiga_AFFS_%2F_BeFS_%2F_QNX_%2F_UFS_%2F_9P_%2F_Ceph_%2F_GFS2-A5D6FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Containers](https://img.shields.io/badge/Containers-Docker_%2F_K8s_IPVS_%2F_VXLAN_%2F_CRIU_%2F_LXC_%2F_binfmt__misc-A5D6FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![ZRAM](https://img.shields.io/badge/Memory-ZRAM_LZ4-A5D6FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Modules](https://img.shields.io/badge/loadable_.ko-390%2B_modules-A5D6FF?style=flat-square&labelColor=1D1B20)](#flashing-modules--verification)

</details>

Custom Linux `4.9.170` (`arm64`) mega-kernel for **Allwinner H313 (`sun50iw9p1`)** Android 10 TV boxes. Built with **AOSP GCC 4.9** (`-mcpu=cortex-a53`) from `orangepi-xunlong/linux-orangepi` (`orange-pi-4.9-sun50iw9`), preserving exact stock `4.9.170` vermagic so vendor modules (`mali_kbase.ko`, `xr819`, etc.) load cleanly alongside hundreds of loadable `.ko` modules.

---

## Stock vs x96q-lobotomy

| Subsystem | Stock Android H313 | x96q-lobotomy |
|---|---|---|
| **CPU frequencies** | `480 – 1344 MHz` | `312 – 1512 MHz` (boots safely capped at `1344 MHz`, `performance` during boot) |
| **GPU (Mali-G31 MP2)** | `504 – 600 MHz`, `100 ms` poll / `100 ms` JS slice | `312 – 700 MHz`, `50 ms` poll / `16 ms` JS slice |
| **Wired LAN (`eth0`)** | AC300 internal 100M EPHY | Official Allwinner H313 `sunxi-ephy.c` (`0x1fb7` + eFuse cali) + GMAC MDIO rescan |
| **HDMI (bad EDID)** | Drops to 720p on broken EDID checksums | Restored `hdmi_basic_mode_tbl` fallback -> native `1920x1080@60` |
| **Memory & Swap** | Stock ZRAM | `ZRAM` (`LZ4`) + `SCHED_TUNE` + optional `cma=192M` U-Boot patch script |
| **Networking & Crypto** | Cubic, minimal netfilter | `BBR` + 13 TCP CCs, `FQ_CODEL`/`HTB`/`netem`, `TPROXY`/`IP_SET`/`NF_TABLES`, ARM64 CE + full cipher/hash suite |
| **USB Wi-Fi / LAN / BT** | Built-in `xr819` only | Out-of-tree `8821au`/`88x2bu`/`8821cu` + full in-tree USB Wi-Fi, USB GbE, 4G/LTE modems, full BT HCI stack |
| **RF / Pentest / Retro** | Stripped | `/dev/lirc0`, full ConfigFS USB Gadget (BadUSB/ISO/MIDI/UVC/RNDIS), SDR/DVB/VHS, NFC, CAN, 1-Wire, Zigbee, HAM AX.25, AppleTalk/IPX/DECnet, Stratum-1 1PPS/PTP |
| **Storage & Containers** | ext4 / vfat | LUKS `dm-crypt`, software RAID-0/1/10/456, LTO tape, CD/DVD, `exFAT`/`NTFS`/`BTRFS`/`XFS`/`Ceph`/`GFS2`/Amiga/BeFS/QNX, full Docker/K8s IPVS/LXC/CRIU |
| **1000 Hz Gamepads** | Stick jitter floods `InputDispatcher` | `xpad.c` stick `fuzz 16 -> 1536`, `flat 128 -> 512` + DualShock/Logitech HID++/FF + `uinput` |

---

## Hardware Fixes Under the Hood

- **AC300 internal 100M EPHY (`eth0`):** Community Orange Pi trees write `0x1f37` instead of `0x1fb7` and omit H313 eFuse calibration (`ephy_cali`), leaving `eth0` stuck in `NO-CARRIER`. Replaced with the official Allwinner H313 `sunxi-ephy.c` (`0x1fb7` clock gating, `0xa819`, eFuse cali) plus `sunxi-gmac.c` MDIO rescan and `0xc0000000` phantom PHY skip.
- **HDMI bad-EDID `1080p60` fallback:** Restored the stock Allwinner `hdmi_basic_mode_tbl` fallback in `hdmi_core.c` when `!core->mode.edid_done`, so displays with factory-broken EDID checksums still negotiate `1920x1080@60`.
- **Board power rail & reboot safety:** Reverted Orange Pi Linux-only hacks (`yt8511_config_out_125m` in `phy_device.c`, commented `pm_power_off` in `psci.c`, commented `sunxi_fb_cursor` in `dev_fb.c`). Kept `vmmc` regulator enabled during shutdown because `axp1530-dldo1` (`3.3V`) is shared with the board's main 3.3V rail on X96Q.
- **Exact `4.9.170` vermagic:** Generates an empty `.scmversion` so out-of-tree and stock vendor `.ko` modules match cleanly.

---

## CPU & GPU Frequency Tables

### CPU (`cpufreq-dt`, `axp1530-dcdc2`)

Extended OPPs are injected inside `drivers/cpufreq/cpufreq-dt.c` **after** `dev_pm_opp_of_cpumask_add_table()` succeeds. Boot runs with `CONFIG_CPU_FREQ_DEFAULT_GOV_PERFORMANCE=y` capped at `1344 MHz` (`policy->max = 1344000`) for fast, safe startup; `1416` and `1512 MHz` remain selectable via sysfs or SmartPack-Kernel Manager.

| Frequency | Voltage | Notes |
|---|---|---|
| `312 MHz` | `880 mV` | Added underclock for cool idle |
| `480 – 1344 MHz` | Stock eFuse OPP | Default boot ceiling (`1344 MHz @ 1.12V`) |
| `1416 MHz` | `1150 mV` | Added mild OC (H616 silicon clock) |
| `1512 MHz` | `1180 mV` | Added OC (within `axp1530-dcdc2` `1.54V` limit) |

### GPU (Mali-G31 MP2, `mali_kbase_devfreq.c`)

Unlocked steps: `312 / 408 / 504 / 540 / 576 / 600 / 648 / 700 MHz`, devfreq polling `50 ms`, `DEFAULT_JS_SCHEDULING_PERIOD_NS` `16 ms`.

> [!WARNING]
> On X96Q boards with `gpu dvfs_status = <0x00>`, `axp1530-dcdc1` is fixed at `0.96V`. Keep daily max at `600 MHz` and test `648 / 700 MHz` per silicon bin.

---

## Driver & Subsystem Matrix

| Category | Included Drivers / Features |
|---|---|
| **USB Wi-Fi (out-of-tree `.ko`)** | `8821au.ko` (TP-Link Archer T2U Plus, 2.4/5 GHz VHT + `monitor`/`AP`/`IBSS`/`P2P`), `88x2bu.ko`, `8821cu.ko` |
| **USB Wi-Fi (in-tree `.ko`)** | `ath9k_htc`, `carl9170`, `rt2500usb`, `rt73usb`, `rt2800usb`, `mt7601u`, `rtl8187`, `rtl8192cu`, `rtl8xxxu`, `brcmfmac`, `zd1211rw`, `p54usb`, `rsi_usb`, `at76c50x_usb`, `rndis_wlan`, `mac80211_hwsim` |
| **USB Ethernet & 4G/LTE Modems** | `ax88179_178a`, `asix`, `r8152`, `smsc95xx`, `smsc75xx`, `lan78xx`, `dm9601`, `mcs7830`, `pegasus`, `rtl8150`, `sr9700`/`sr9800`, `ch9200`, `cdc_ether`/`eem`/`ncm`, `rndis_host`, `qmi_wwan`, `cdc_mbim`, `sierra_net`, `option`, `qcserial`, `cdc_acm` |
| **Bluetooth** | `btusb`, `btsdio`, `hci_uart` (`H4`/`BCSP`/`ATH3K`/`LL`/`3WIRE`/`INTEL`/`BCM`/`QCA`), `bfusb`, `bpa10x`, `btmrvl`, `RFCOMM`/`HIDP`/`BNEP`/`6LoWPAN` |
| **RF, SDR, VHS, HAM & Pentest** | `/dev/lirc0` IR RX (`sunxi-ir-rx`), `RTL2832 SDR`/`HackRF`/`Airspy`/`MSI2500`, `DVB-USB v2`, EasyCAP VHS (`stk1160`/`em28xx`/`usbtv`), `NFC` (`pn533_usb`/`port100`/`nfcmrvl_usb`), `CAN` (`slcan`/`gs_usb`/`peak_usb`/`vcan`), `1-Wire` iButton (`ds2490`/`ds2482`), `IEEE 802.15.4` (`atusb`/`cc2520`/`mrf24j40`), `HAM Radio` (`ax25`/`netrom`/`rose`/`mkiss`/`6pack`/`bpqether`), Stratum-1 NTP (`pps_gpio`/`pps_ldisc`/`ptp`) |
| **USB Gadget (ConfigFS OTG)** | `f_hid` (BadUSB), `mass_storage` (bootable ISO/USB), `ecm`, `rndis`, `f_midi`, `f_printer`, `f_uvc` |
| **USB Peripherals, Audio & Meme** | `usbserial` (`cp210x`/`ftdi_sio`/`ch341`/`pl2303`), `snd-usb-audio`, `snd-rawmidi`/`virmidi`/`caiaq`/`line6`, `uvcvideo`, `uas`, `usblp`, `trancevibrator`, `legousbtower`, `usbsevseg`, `xpad` (1000 Hz + FF/LEDs), `hid-sony` (FF), `hid-logitech-hidpp`, `hid-microsoft`, `uinput` |
| **Networking, Tunnels & Crypto** | `BBR` + 13 TCP CCs, `FQ_CODEL`/`HTB`/`TBF`/`netem`, `TPROXY`/`IP_SET`/`NF_TABLES`/`TTL`, `IPsec` (`ESP`/`AH`/`IPComp`), `GRE`/`IPIP`/`L2TPv3`/`PPP`/`PPPoE`/`MPPE`, `MPLS`, `SCTP`, `DCCP`, `B.A.T.M.A.N.`, `Open vSwitch`, `AppleTalk`, `IPX`, `DECnet`, `X.25`/`LAPB`, `Phonet`; ARM64 `AES/SHA2/GHASH/CRC32` + `ChaCha20/Poly1305/Twofish/Serpent/Blowfish/Camellia/Cast5/Cast6/Salsa20/SHA3/Whirlpool/RIPEMD` |
| **Storage, Encryption & FS** | `LUKS dm-crypt`, `dm-thin`/`dm-cache`/`dm-snapshot`, `MD RAID-0/1/10/456`, SCSI tape (`st`), optical CD/DVD (`sr`/`sg`), `exfat.ko`, `NTFS`, `BTRFS`, `XFS`, `HFS+`, `F2FS`, `CIFS/SMB3`, `NFSv4`, `OverlayFS`, `SquashFS`, `ISO9660`/`UDF`, `JFS`/`ReiserFS`/`NILFS2`/`9P`/`Ceph`/`GFS2`/`AFFS`/`BeFS`/`QNX4`/`QNX6`/`UFS`/`ADFS`, `USB/IP`, `NBD`, `iSCSI` |
| **Containers & Virtualization** | Full Docker/K8s/LXC cgroups (`pids`/`hugetlb`/`perf`/`net_prio`/`net_cls`/`memcg_swap`/`blkio_throttling`), namespaces, `IP_VS` (kube-proxy), `VXLAN`/`GENEVE`/`IPVLAN`/`MACVLAN`, `bridge VLAN filtering`, `SECCOMP`, `CRIU` (`CHECKPOINT_RESTORE`), `binfmt_misc`, `ZRAM` (`LZ4`) |

---

## Hardware Compatibility & Unbrick

- **Verified hardware:** **X96Q / ATOM-216AL** (Allwinner H313, 2 GB DDR3, 16 GB eMMC, `AXP1530` PMIC, `xr819` Wi-Fi, `AC300` internal 100M EPHY, `slimBOXtv` Android 10 + Magisk).
- **Other X96Q revisions:** X96Q boards exist with different Wi-Fi chips (`sv6256p`, `rtl8189ftv`, `esp8089`) and RAM layouts. Because `Image` is repacked onto **your own** `stock_boot.img`, your board's DTB and vendor ramdisk are preserved — however, non-`xr819` stock Wi-Fi drivers may still rely on their original `/vendor/modules/*.ko` (which remain compatible thanks to preserved `4.9.170` vermagic).
- **Unbrick / Rollback:**
  - If ADB/recovery is reachable: `dd if=stock_boot.img of=/dev/block/mmcblk0p3 bs=4M && sync`.
  - If hard-bootlooping: hold the hidden reset button inside the **3.5 mm AV port** with a toothpick while plugging USB-A-to-A into the OTG port and flash your stock `.img` via **PhoenixSuit / LiveSuit** (Allwinner FEL mode is in BootROM and cannot be bricked by a bad `boot` partition).

---

## Repository Layout

- `lobotomy.config` — kernel config fragment merged onto `sun50iw9p1smp_android_defconfig`
- `scripts/apply_patches.py` — idempotent source patcher (`xpad`, `sunxi-ephy`, `sunxi-gmac`, `hdmi_core`, `cpufreq-dt`, `mali_kbase_devfreq`, Orange Pi reverts, `.scmversion`)
- `scripts/sunxi-ephy-official.c` — official Allwinner H313 AC300 EPHY driver
- `scripts/patch_uboot_cma.py` — safe CRC32-verified U-Boot `env` (`mmcblk0p2`) CMA patcher (`64M -> 192M`)
- `.github/workflows/build-kernel.yml` — automated CI pipeline building `Image` + all in-tree and out-of-tree `.ko` modules

---

## Build

### GitHub Actions
Push to `main` or trigger `.github/workflows/build-kernel.yml` (`workflow_dispatch`). CI publishes `x96q-lobotomy-4.9.170.tar.gz` containing `Image` and all loadable `.ko` modules.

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
make -j$(nproc) Image modules
```

Out-of-tree modules (`8821au`, `88x2bu`, `8821cu`, `exfat`) are built against the compiled `ksrc` tree via `make KSRC=$PWD ARCH=arm64 CROSS_COMPILE="$CROSS_COMPILE" -j$(nproc)` (see `.github/workflows/build-kernel.yml` for exact flags).

---

## Flashing, Modules & Verification

> [!CAUTION]
> Always pull and keep a verified backup of your stock `boot` partition (`/dev/block/mmcblk0p3`) before flashing.

### 1. Flash `Image` via Magisk `magiskboot`

```sh
dd if=/dev/block/mmcblk0p3 of=/data/local/tmp/stock_boot.img bs=4M
/data/adb/magisk/magiskboot unpack /data/local/tmp/stock_boot.img
cp Image kernel
/data/adb/magisk/magiskboot repack /data/local/tmp/stock_boot.img boot_new.img
dd if=boot_new.img of=/dev/block/mmcblk0p3 bs=4M
sync
```

### 2. Installing & Loading `.ko` Modules (and Wi-Fi Firmware)

Extract the `.ko` files from `x96q-lobotomy-4.9.170.tar.gz` into a persistent Magisk module directory (e.g. `/data/adb/modules/x96q_lobotomy/extra_ko/`) or `/vendor/lib/modules` via Magisk overlay:

```sh
# Load any module on demand (example: TP-Link Archer T2U Plus / exFAT / dm-crypt)
insmod /data/adb/modules/x96q_lobotomy/extra_ko/8821au.ko
insmod /data/adb/modules/x96q_lobotomy/extra_ko/exfat.ko
```

- **Firmware blobs:** Out-of-tree Realtek Wi-Fi drivers (`8821au.ko`, `88x2bu.ko`, `8821cu.ko`) embed their firmware and work standalone. In-tree USB Wi-Fi drivers (`ath9k_htc`, `mt7601u`, `rt2800usb`, `brcmfmac`) require standard `linux-firmware` blobs placed in `/vendor/etc/firmware` (the kernel cmdline `firmware_class.path=/vendor/etc/firmware` loads them automatically via Magisk overlay).

### 3. U-Boot CMA Bump (`64M` -> `192M`)

Stock H313 firmware ships with `cma=64M`, which starves 1080p/4K hardware decode and Mali-G31 buffers. Use the included CRC32-verified script [`scripts/patch_uboot_cma.py`](scripts/patch_uboot_cma.py):

```sh
# 1. Dump stock env partition from X96Q (keep env_stock.bin safe!)
adb shell "su -c 'dd if=/dev/block/mmcblk0p2 of=/data/local/tmp/env_stock.bin'"
adb pull /data/local/tmp/env_stock.bin .

# 2. Patch cma=64M -> cma=192M with verified CRC32
python3 scripts/patch_uboot_cma.py env_stock.bin env_cma192.bin 192M

# 3. Flash back to mmcblk0p2
adb push env_cma192.bin /data/local/tmp/env_cma192.bin
adb shell "su -c 'dd if=/data/local/tmp/env_cma192.bin of=/dev/block/mmcblk0p2 && sync'"
```

### 4. Post-Boot One-Liner Check

```sh
uname -a && cat /sys/devices/system/cpu/cpufreq/policy0/scaling_available_frequencies && cat /sys/class/devfreq/gpu/available_frequencies && grep CmaTotal /proc/meminfo && ip -4 addr show eth0 | grep inet
```

---

## Credits & Upstream

- Kernel base: [orangepi-xunlong/linux-orangepi](https://github.com/orangepi-xunlong/linux-orangepi) (`orange-pi-4.9-sun50iw9`)
- Out-of-tree USB Wi-Fi: [morrownr/8821au-20210708](https://github.com/morrownr/8821au-20210708), [morrownr/88x2bu-20210701](https://github.com/morrownr/88x2bu-20210701), [morrownr/8821cu-20210916](https://github.com/morrownr/8821cu-20210916)
- Out-of-tree exFAT: [arter97/exfat-linux](https://github.com/arter97/exfat-linux)

---

## License

Build scripts, config fragments, and documentation are licensed under the **MIT License** ([LICENSE](LICENSE)). Linux kernel driver sources (`scripts/sunxi-ephy-official.c`) remain under **GPL-2.0**.
