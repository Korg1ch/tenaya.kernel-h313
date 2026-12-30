# x96q-lobotomy

[![build](https://img.shields.io/badge/build-GitHub_Actions-3DDC84?style=flat-square&labelColor=1D1B20)](https://github.com/Korg1ch/x96q-lobotomy/actions)
[![Linux](https://img.shields.io/badge/Linux-4.9.170-3DDC84?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![arch](https://img.shields.io/badge/arch-arm64_AArch64-3DDC84?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![vermagic](https://img.shields.io/badge/vermagic-4.9.170_exact-73DC91?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![SoC](https://img.shields.io/badge/SoC-Allwinner_H313-E0A96D?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![platform](https://img.shields.io/badge/platform-sun50iw9p1-E0A96D?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![silicon](https://img.shields.io/badge/silicon-H616_compat-E0A96D?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![board](https://img.shields.io/badge/board-X96Q_ATOM--216AL-E0A96D?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![ROM](https://img.shields.io/badge/ROM-Android_10_slimBOXtv-3DDC84?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![root](https://img.shields.io/badge/root-Magisk_ready-3DDC84?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![PMIC](https://img.shields.io/badge/PMIC-AXP1530-E0A96D?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![toolchain](https://img.shields.io/badge/toolchain-AOSP_GCC_4.9-6C9BCF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![KCFLAGS](https://img.shields.io/badge/KCFLAGS--mcpu%3Dcortex-a53-6C9BCF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![license](https://img.shields.io/badge/license-MIT_%2F_GPL--2.0-CCC2DC?style=flat-square&labelColor=1D1B20)](LICENSE)
[![modules](https://img.shields.io/badge/modules-482_loadable_.ko-A5D6FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![KVM](https://img.shields.io/badge/KVM-arm64_EL2_ready-FF7B72?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![CPU_OPP](https://img.shields.io/badge/CPU_OPP-312--1512_MHz-FF7B72?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![boot_gov](https://img.shields.io/badge/boot_gov-performance_1344MHz-FF7B72?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![governors](https://img.shields.io/badge/governors-schedutil_interactive_ondemand-FF7B72?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![GPU](https://img.shields.io/badge/GPU-Mali--G31_MP2-FF7B72?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![GPU_OPP](https://img.shields.io/badge/GPU_OPP-312--700_MHz-FF7B72?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Mali_JS](https://img.shields.io/badge/Mali_JS-16_ms_slice-FF7B72?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![devfreq](https://img.shields.io/badge/devfreq-50_ms_poll-FF7B72?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![CMA](https://img.shields.io/badge/CMA-192_MB_script-FF7B72?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![ZRAM](https://img.shields.io/badge/ZRAM-LZ4_swap-FF7B72?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![EAS](https://img.shields.io/badge/EAS-SCHED__TUNE-FF7B72?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![eBPF](https://img.shields.io/badge/eBPF-BPF__SYSCALL-FF7B72?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![eBPF_JIT](https://img.shields.io/badge/eBPF_JIT-arm64_JIT-FF7B72?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![tracing](https://img.shields.io/badge/tracing-KPROBES-FF7B72?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![tracing](https://img.shields.io/badge/tracing-FTRACE-FF7B72?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![tracing](https://img.shields.io/badge/tracing-FUNCTION__GRAPH-FF7B72?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![tracing](https://img.shields.io/badge/tracing-DYNAMIC__FTRACE-FF7B72?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![AC300_EPHY](https://img.shields.io/badge/AC300_EPHY-0x1fb7_%2B_eFuse-73DC91?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![sunxi--gmac](https://img.shields.io/badge/sunxi--gmac-MDIO_rescan-73DC91?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![HDMI](https://img.shields.io/badge/HDMI-1080p60_bad--EDID-73DC91?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![dldo1_3.3V](https://img.shields.io/badge/dldo1_3.3V-safe_reboot-73DC91?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![xpad](https://img.shields.io/badge/xpad-1000Hz_defuzz_%2B_FF-73DC91?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![IR_RX](https://img.shields.io/badge/IR_RX-%2Fdev%2Flirc0-73DC91?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![I2C](https://img.shields.io/badge/I2C-i2c--dev-73DC91?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![SPI](https://img.shields.io/badge/SPI-spidev-73DC91?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Wi--Fi](https://img.shields.io/badge/Wi--Fi-8821au_Monitor%2FAP-6C9BCF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Wi--Fi](https://img.shields.io/badge/Wi--Fi-88x2bu-6C9BCF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Wi--Fi](https://img.shields.io/badge/Wi--Fi-8821cu-6C9BCF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Wi--Fi](https://img.shields.io/badge/Wi--Fi-xr819_stock-6C9BCF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Wi--Fi](https://img.shields.io/badge/Wi--Fi-ath9k__htc-6C9BCF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Wi--Fi](https://img.shields.io/badge/Wi--Fi-carl9170-6C9BCF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Wi--Fi](https://img.shields.io/badge/Wi--Fi-rt2500usb-6C9BCF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Wi--Fi](https://img.shields.io/badge/Wi--Fi-rt73usb-6C9BCF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Wi--Fi](https://img.shields.io/badge/Wi--Fi-rt2800usb-6C9BCF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Wi--Fi](https://img.shields.io/badge/Wi--Fi-mt7601u-6C9BCF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Wi--Fi](https://img.shields.io/badge/Wi--Fi-rtl8187-6C9BCF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Wi--Fi](https://img.shields.io/badge/Wi--Fi-rtl8192cu-6C9BCF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Wi--Fi](https://img.shields.io/badge/Wi--Fi-rtl8xxxu-6C9BCF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Wi--Fi](https://img.shields.io/badge/Wi--Fi-brcmfmac-6C9BCF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Wi--Fi](https://img.shields.io/badge/Wi--Fi-zd1211rw-6C9BCF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Wi--Fi](https://img.shields.io/badge/Wi--Fi-p54usb-6C9BCF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Wi--Fi](https://img.shields.io/badge/Wi--Fi-rsi__usb-6C9BCF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Wi--Fi_Lab](https://img.shields.io/badge/Wi--Fi_Lab-mac80211__hwsim-6C9BCF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![USB_GbE](https://img.shields.io/badge/USB_GbE-AX88179__178A-6C9BCF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![USB_GbE](https://img.shields.io/badge/USB_GbE-RTL8152-6C9BCF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![USB_LAN](https://img.shields.io/badge/USB_LAN-ASIX-6C9BCF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![USB_LAN](https://img.shields.io/badge/USB_LAN-SMSC95XX-6C9BCF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![USB_LAN](https://img.shields.io/badge/USB_LAN-SMSC75XX-6C9BCF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![USB_LAN](https://img.shields.io/badge/USB_LAN-LAN78XX-6C9BCF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![USB_LAN](https://img.shields.io/badge/USB_LAN-DM9601-6C9BCF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![USB_LAN](https://img.shields.io/badge/USB_LAN-MCS7830-6C9BCF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![USB_LAN](https://img.shields.io/badge/USB_LAN-SR9700_SR9800-6C9BCF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![USB_LAN](https://img.shields.io/badge/USB_LAN-CH9200-6C9BCF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![USB_LAN](https://img.shields.io/badge/USB_LAN-CDC__ETHER_RNDIS-6C9BCF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![4G_LTE](https://img.shields.io/badge/4G_LTE-QMI__WWAN-6C9BCF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![4G_LTE](https://img.shields.io/badge/4G_LTE-CDC__MBIM-6C9BCF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![4G_LTE](https://img.shields.io/badge/4G_LTE-CDC__NCM-6C9BCF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![MCU_USB](https://img.shields.io/badge/MCU_USB-CDC__ACM-6C9BCF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Bluetooth](https://img.shields.io/badge/Bluetooth-btusb_BCM_RTL_Intel-6C9BCF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Bluetooth](https://img.shields.io/badge/Bluetooth-hci__uart_btsdio-6C9BCF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![BT_Proto](https://img.shields.io/badge/BT_Proto-RFCOMM_HIDP_BNEP_6LoWPAN-6C9BCF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![TCP](https://img.shields.io/badge/TCP-BBR-58A6FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![TCP_CC](https://img.shields.io/badge/TCP_CC-13_algorithms-58A6FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![QoS](https://img.shields.io/badge/QoS-FQ__CODEL-58A6FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![QoS](https://img.shields.io/badge/QoS-HTB_TBF_SFQ-58A6FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![QoS](https://img.shields.io/badge/QoS-netem_emulation-58A6FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Netfilter](https://img.shields.io/badge/Netfilter-TPROXY-58A6FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Netfilter](https://img.shields.io/badge/Netfilter-IP__SET-58A6FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Netfilter](https://img.shields.io/badge/Netfilter-NF__TABLES-58A6FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Enterprise](https://img.shields.io/badge/Enterprise-VRF_L3__MASTER-58A6FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Enterprise](https://img.shields.io/badge/Enterprise-MACsec_802.1AE-58A6FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Enterprise](https://img.shields.io/badge/Enterprise-HSR_Ring-58A6FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Enterprise](https://img.shields.io/badge/Enterprise-Open_vSwitch-58A6FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Enterprise](https://img.shields.io/badge/Enterprise-B.A.T.M.A.N._Mesh-58A6FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Enterprise](https://img.shields.io/badge/Enterprise-MPLS_Routing-58A6FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Enterprise](https://img.shields.io/badge/Enterprise-LACP_Team_Bonding-58A6FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Tunnels](https://img.shields.io/badge/Tunnels-IPsec_ESP_AH-58A6FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Tunnels](https://img.shields.io/badge/Tunnels-GRE_IPIP_SIT-58A6FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Tunnels](https://img.shields.io/badge/Tunnels-L2TPv3-58A6FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Tunnels](https://img.shields.io/badge/Tunnels-PPP_PPPoE_MPPE-58A6FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Tunnels](https://img.shields.io/badge/Tunnels-VXLAN_GENEVE-58A6FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Proto](https://img.shields.io/badge/Proto-SCTP_DCCP-58A6FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Retro_Net](https://img.shields.io/badge/Retro_Net-AppleTalk-58A6FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Retro_Net](https://img.shields.io/badge/Retro_Net-Novell_IPX-58A6FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Retro_Net](https://img.shields.io/badge/Retro_Net-DECnet_X.25_Phonet-58A6FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![ARM64_CE](https://img.shields.io/badge/ARM64_CE-AES--CE-F2CC60?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![ARM64_CE](https://img.shields.io/badge/ARM64_CE-SHA2--CE-F2CC60?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![ARM64_CE](https://img.shields.io/badge/ARM64_CE-GHASH--CE-F2CC60?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![ARM64_CE](https://img.shields.io/badge/ARM64_CE-CRC32-F2CC60?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Cipher](https://img.shields.io/badge/Cipher-ChaCha20_NEON-F2CC60?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Cipher](https://img.shields.io/badge/Cipher-Poly1305-F2CC60?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Cipher](https://img.shields.io/badge/Cipher-Twofish-F2CC60?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Cipher](https://img.shields.io/badge/Cipher-Serpent-F2CC60?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Cipher](https://img.shields.io/badge/Cipher-Blowfish-F2CC60?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Cipher](https://img.shields.io/badge/Cipher-Camellia-F2CC60?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Cipher](https://img.shields.io/badge/Cipher-Cast5_Cast6-F2CC60?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Cipher](https://img.shields.io/badge/Cipher-Salsa20_Anubis_Khazad-F2CC60?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Hash](https://img.shields.io/badge/Hash-SHA3_SHA512-F2CC60?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Hash](https://img.shields.io/badge/Hash-Whirlpool_RIPEMD_Tiger-F2CC60?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Security](https://img.shields.io/badge/Security-TPM_I2C_TCG-F2CC60?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Security](https://img.shields.io/badge/Security-HW__RANDOM_TRNG-F2CC60?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![USB_Gadget](https://img.shields.io/badge/USB_Gadget-BadUSB_f__hid-D2A8FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![USB_Gadget](https://img.shields.io/badge/USB_Gadget-Mass_Storage_ISO-D2A8FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![USB_Gadget](https://img.shields.io/badge/USB_Gadget-ECM_RNDIS_NIC-D2A8FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![USB_Gadget](https://img.shields.io/badge/USB_Gadget-MIDI_Synth-D2A8FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![USB_Gadget](https://img.shields.io/badge/USB_Gadget-Printer_UVC_Cam-D2A8FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![SDR](https://img.shields.io/badge/SDR-RTL--SDR_RTL2832-D2A8FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![SDR](https://img.shields.io/badge/SDR-HackRF_Airspy_MSI2500-D2A8FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![HAM_Radio](https://img.shields.io/badge/HAM_Radio-AX.25_NETROM_ROSE-D2A8FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![HAM_Radio](https://img.shields.io/badge/HAM_Radio-MKISS_6PACK_BPQ-D2A8FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![RF](https://img.shields.io/badge/RF-NFC_PN533_Port100-D2A8FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![RF](https://img.shields.io/badge/RF-IEEE_802.15.4_Zigbee-D2A8FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Bus](https://img.shields.io/badge/Bus-CAN_slcan_gs__usb_peak-D2A8FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Bus](https://img.shields.io/badge/Bus-1--Wire_iButton_DS2490-D2A8FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Lab](https://img.shields.io/badge/Lab-USB--TMC_Oscilloscopes-D2A8FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Stratum--1](https://img.shields.io/badge/Stratum--1-1PPS_GPIO_PTP_1588-D2A8FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Displays](https://img.shields.io/badge/Displays-DisplayLink_FB__UDL-D2A8FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![SPI_TFT](https://img.shields.io/badge/SPI_TFT-ILI9341_ST7735_ST7789-D2A8FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![OLED_LCD](https://img.shields.io/badge/OLED_LCD-SSD1306_Nokia5110_HD44780-D2A8FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![VHS_DVB](https://img.shields.io/badge/VHS_DVB-EasyCAP_STK1160_EM28XX-D2A8FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Studio](https://img.shields.io/badge/Studio-RawMIDI_CAIAQ_Line6-D2A8FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Sensors](https://img.shields.io/badge/Sensors-IIO_BMP280_DHT11_MPU6050-D2A8FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Sensors](https://img.shields.io/badge/Sensors-INA2XX_ADS1015_HID_Hub-D2A8FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Tablets](https://img.shields.io/badge/Tablets-Wacom_Touchscreens-D2A8FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![HID](https://img.shields.io/badge/HID-Wii_Remote_DualShock-D2A8FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![HID](https://img.shields.io/badge/HID-Logitech_Corsair_Roccat-D2A8FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Meme_USB](https://img.shields.io/badge/Meme_USB-TranceVibrator_LegoTower_7Seg-D2A8FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Encryption](https://img.shields.io/badge/Encryption-LUKS_dm--crypt-A5D6FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![RAID](https://img.shields.io/badge/RAID-MD_RAID0_1_10_456-A5D6FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![LVM_DM](https://img.shields.io/badge/LVM_DM-dm--thin_dm--cache-A5D6FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Tape](https://img.shields.io/badge/Tape-SCSI_LTO_DAT_st-A5D6FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Optical](https://img.shields.io/badge/Optical-CD_DVD_Blu--ray_sr_sg-A5D6FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![FS](https://img.shields.io/badge/FS-exFAT_NTFS_F2FS-A5D6FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![FS](https://img.shields.io/badge/FS-BTRFS_XFS_HFS%2B-A5D6FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![FS](https://img.shields.io/badge/FS-OverlayFS_SquashFS-A5D6FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![NetFS](https://img.shields.io/badge/NetFS-CIFS_SMB3_NFSv4-A5D6FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Cluster_FS](https://img.shields.io/badge/Cluster_FS-Ceph_GFS2_OCFS2-A5D6FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Retro_FS](https://img.shields.io/badge/Retro_FS-Amiga_AFFS_BeFS-A5D6FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Retro_FS](https://img.shields.io/badge/Retro_FS-QNX4_QNX6_UFS_ADFS-A5D6FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Retro_FS](https://img.shields.io/badge/Retro_FS-ReiserFS_JFS_NILFS2_9P-A5D6FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Block](https://img.shields.io/badge/Block-USB%2FIP_NBD_iSCSI-A5D6FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Containers](https://img.shields.io/badge/Containers-Docker_100%25_cgroups-A5D6FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Containers](https://img.shields.io/badge/Containers-K8s_IP__VS_kube--proxy-A5D6FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Containers](https://img.shields.io/badge/Containers-LXC_namespaces-A5D6FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Containers](https://img.shields.io/badge/Containers-CRIU_Checkpoint-A5D6FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Containers](https://img.shields.io/badge/Containers-SECCOMP_Filter-A5D6FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)
[![Exec](https://img.shields.io/badge/Exec-binfmt__misc-A5D6FF?style=flat-square&labelColor=1D1B20)](#driver--subsystem-matrix)

Custom Linux `4.9.170` (`arm64`) mega-kernel for **Allwinner H313 (`sun50iw9p1`)** Android 10 TV boxes. Built with **AOSP GCC 4.9** (`-mcpu=cortex-a53`) from `orangepi-xunlong/linux-orangepi` (`orange-pi-4.9-sun50iw9`), preserving exact stock `4.9.170` vermagic so vendor modules (`mali_kbase.ko`, `xr819`, etc.) load cleanly alongside hundreds of loadable `.ko` modules.

> [!CAUTION]
> **DISCLAIMER OF LIABILITY:** This kernel, config, and helper scripts are provided **"AS IS"** without warranty of any kind. Flashing custom kernels, patching U-Boot `env` (`mmcblk0p2`), or overclocking CPU/GPU carries inherent risk of bootloops, data loss, eMMC corruption, thermal throttling, or permanent hardware damage. You assume 100% responsibility for your device. Always dump and verify `stock_boot.img` (`mmcblk0p3`) and `env_stock.bin` (`mmcblk0p2`) before touching anything.

> [!WARNING]
> **RF / PENTEST / LEGAL NOTICE:** Monitor-mode Wi-Fi (`8821au`/`ath9k_htc`), `USB_CONFIGFS_F_HID` (BadUSB), SDR, HAM Radio (`AX.25`), NFC, CAN, and IEEE 802.15.4 drivers are included strictly for hardware research, diagnostics, and authorized lab testing on devices and networks you own. Radio transmission without an appropriate license or unauthorized network auditing is illegal in most jurisdictions.

> [!IMPORTANT]
> **BOARD REVISIONS:** X96Q boxes ship under identical shells with different PCBs, RAM layouts, and Wi-Fi chips (`xr819`, `sv6256p`, `rtl8189ftv`, `esp8089`). Verified on **ATOM-216AL** (H313, 2/16 GB, `AXP1530`, `xr819`, `AC300`). Always repack `Image` onto **your own** `stock_boot.img` so your board DTB and vendor ramdisk stay intact.

> [!TIP]
> **COOLING:** Sustained CPU `1416/1512 MHz` or GPU `648/700 MHz` loads will quickly saturate the tiny stock aluminum heatsink on an X96Q. Use thermal paste / a bigger heatsink or keep daily limits at `1344 MHz` CPU / `600 MHz` GPU.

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
| **Lab, Displays & Sensors** | `USB-TMC` oscilloscopes (Rigol/Tektronix/Keysight), `DisplayLink` (`fb_udl`), SPI TFT/OLED (`ILI9341`/`ST7735R`/`ST7789V`/`SSD1306`/`SSD1331`/`SSD1351`/`HX8357D`/`PCD8544` Nokia 5110), `HD44780` 16x2 LCD, `IIO` (`BMP280`/`DHT11`/`MPU6050`/`INA2XX`/`ADS1015`/`BH1750`/`MAX30100` + `HID Sensor Hub`) |
| **Tablets, Touch & HID** | `Wacom`, `Wii Remote`, `Corsair`, `Roccat`, `PicoLCD`, `Apple`/`MagicMouse`, `Multitouch`, `USB Touchscreens` (eGalax/Elo/3M), `joydev`, `gameport` |
| **Enterprise Net, Tracing & KVM** | `VRF` (`L3_MASTER`), `MACsec` (802.1AE), `HSR` rings, `Team`/`LACP`, `NLMON`, `KVM` (EL2 ready), `eBPF` (`BPF_SYSCALL` + ARM64 JIT), `Kprobes`, `Ftrace` (`function_graph` + `dynamic_ftrace`), `TPM` (`I2C Infineon/Nuvoton`), `HW_RANDOM`, `i2c-dev`, `spidev` |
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
