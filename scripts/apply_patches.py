#!/usr/bin/env python3
"""Apply x96q-lobotomy H313 kernel patches cleanly to the Allwinner 4.9.170 source tree."""
import os
import re
import shutil
import sys

KDIR = sys.argv[1] if len(sys.argv) > 1 else "."
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))


def patch_xpad():
    """Raise kernel evdev stick fuzz/flat so 1000Hz 8BitDo sticks don't flood InputDispatcher."""
    p = os.path.join(KDIR, "drivers/input/joystick/xpad.c")
    if not os.path.exists(p):
        print("[WARN] xpad.c not found")
        return
    src = open(p, "r", encoding="utf-8", errors="ignore").read()
    updated = re.sub(
        r"(input_set_abs_params\s*\([^,]+,\s*[^,]+,\s*-32768,\s*32767,\s*)16(\s*,\s*)128(\s*\))",
        r"\g<1>1536\g<2>512\g<3>",
        src,
    )
    if updated != src:
        open(p, "w", encoding="utf-8").write(updated)
        print("[OK] Patched xpad.c stick fuzz 16->1536, flat 128->512")
    else:
        print("[WARN] xpad.c pattern not found")


def patch_sunxi_mmc_shutdown():
    """Disabled: on X96Q axp1530-dldo1 (vmmc) is shared with the board 3.3V rail."""
    print("[INFO] sunxi-mmc.c vmmc shutdown disabled (dldo1 shared with board 3.3V)")


def patch_ac300_ephy():
    """Install official Allwinner H313 AC300 EPHY driver (0x1fb7 + eFuse cali) + GMAC MDIO rescan."""
    src_ephy = os.path.join(SCRIPT_DIR, "sunxi-ephy-official.c")
    dst_ephy = os.path.join(KDIR, "drivers/net/phy/sunxi-ephy.c")
    if os.path.exists(src_ephy) and os.path.exists(dst_ephy):
        shutil.copyfile(src_ephy, dst_ephy)
        print("[OK] Installed official Allwinner H313 sunxi-ephy.c (AC300 0x1fb7 + eFuse cali)")
    else:
        print(f"[WARN] sunxi-ephy-official.c or dst missing: {src_ephy}")

    p_gmac = os.path.join(KDIR, "drivers/net/ethernet/allwinner/sunxi-gmac.c")
    if os.path.exists(p_gmac):
        src = open(p_gmac, "r", encoding="utf-8", errors="ignore").read()
        if "0xc0000000" not in src:
            old_scan = """\t\tfor (addr = 0; addr < PHY_MAX_ADDR; addr++) {
\t\t\tstruct phy_device *phydev_tmp = mdiobus_get_phy(new_bus, addr);

\t\t\tif (phydev_tmp && (phydev_tmp->phy_id != 0x00)) {
\t\t\t\tphydev = phydev_tmp;
\t\t\t\tg_phy_addr = addr;
\t\t\t\tbreak;
\t\t\t}
\t\t}"""
            new_scan = """\t\tfor (addr = 0; addr < PHY_MAX_ADDR; addr++) {
\t\t\tstruct phy_device *phydev_tmp = mdiobus_get_phy(new_bus, addr);

\t\t\tif (IS_ERR_OR_NULL(phydev_tmp) || phydev_tmp->phy_id == 0xffff) {
\t\t\t\tif (!IS_ERR_OR_NULL(phydev_tmp))
\t\t\t\t\tphy_device_remove(phydev_tmp);
\t\t\t\tphydev_tmp = mdiobus_scan(new_bus, addr);
\t\t\t}

\t\t\tif (IS_ERR_OR_NULL(phydev_tmp) || phydev_tmp->phy_id == 0xffff ||
\t\t\t    phydev_tmp->phy_id == 0x00 || phydev_tmp->phy_id == 0xc0000000)
\t\t\t\tcontinue;

\t\t\tphydev = phydev_tmp;
\t\t\tg_phy_addr = addr;
\t\t\tbreak;
\t\t}"""
            assert old_scan in src, "sunxi-gmac.c MDIO scan loop not found"
            src = src.replace(old_scan, new_scan, 1)

            old_open = """\tret = geth_phy_init(ndev);
\tif (ret)
\t\tgoto err;"""
            new_open = """\tret = geth_phy_init(ndev);
\tif (ret) {
\t\tnetdev_info(ndev, "retrying geth_phy_init after AC300 wakeup...\\n");
\t\tret = geth_phy_init(ndev);
\t\tif (ret)
\t\t\tgoto err;
\t}"""
            if old_open in src:
                src = src.replace(old_open, new_open, 1)

            open(p_gmac, "w", encoding="utf-8").write(src)
            print("[OK] Patched sunxi-gmac.c MDIO rescan + AC300 skip (0xc0000000)")


def patch_mali_js_period():
    """Reduce Mali-G31 default js_scheduling_period from 100ms to 16ms."""
    for root, _, files in os.walk(os.path.join(KDIR, "modules/gpu/mali-bifrost")):
        for f in files:
            if f in ("mali_kbase_core_linux.c", "mali_kbase_js_defs.h"):
                p = os.path.join(root, f)
                src = open(p, "r", encoding="utf-8", errors="ignore").read()
                updated = re.sub(
                    r"(#define\s+DEFAULT_JS_SCHEDULING_PERIOD_NS\s+)\(100\s*\*\s*1000000",
                    r"\g<1>(16 * 1000000",
                    src,
                )
                if updated != src:
                    open(p, "w", encoding="utf-8").write(updated)
                    print(f"[OK] Patched {p}: DEFAULT_JS_SCHEDULING_PERIOD_NS -> 16ms")


def patch_revert_orangepi_linux_hacks():
    """Revert Orange Pi Zero 2 Linux-only hacks that diverge from stock Android H313."""
    p_phy = os.path.join(KDIR, "drivers/net/phy/phy_device.c")
    if os.path.exists(p_phy):
        src = open(p_phy, "r", encoding="utf-8", errors="ignore").read()
        if "yt8511_config_out_125m" in src:
            updated = re.sub(
                r"[^\n]*yt8511_config_out_125m[^\n]*\n",
                "/* yt8511_config_out_125m disabled for H313 */\n",
                src,
            )
            open(p_phy, "w", encoding="utf-8").write(updated)
            print("[OK] Patched phy_device.c: removed yt8511_config_out_125m")

    p_psci = os.path.join(KDIR, "drivers/firmware/psci.c")
    if os.path.exists(p_psci):
        src = open(p_psci, "r", encoding="utf-8", errors="ignore").read()
        changed = False
        if "//pm_power_off = psci_sys_poweroff;" in src:
            src = src.replace("//pm_power_off = psci_sys_poweroff;", "pm_power_off = psci_sys_poweroff;")
            changed = True
        if "\tarm_pm_restart = psci_sys_reset;" in src:
            src = src.replace("\tarm_pm_restart = psci_sys_reset;", "\t/* arm_pm_restart = psci_sys_reset; — let sunxi_wdt_restart handle H313 reboot */")
            changed = True
        if changed:
            open(p_psci, "w", encoding="utf-8").write(src)
            print("[OK] Patched psci.c: restored pm_power_off, delegated reboot to sunxi_wdt_restart")

    p_fb = os.path.join(KDIR, "drivers/video/fbdev/sunxi/disp2/disp/dev_fb.c")
    if os.path.exists(p_fb):
        src = open(p_fb, "r", encoding="utf-8", errors="ignore").read()
        if "/*static int sunxi_fb_cursor" in src:
            src = src.replace("/*static int sunxi_fb_cursor", "static int sunxi_fb_cursor")
            src = src.replace("return 0;\n}*/", "return 0;\n}")
            src = re.sub(r"/\*\s*(\.fb_cursor\s*=\s*sunxi_fb_cursor,)\s*\*/", r"\t\1", src)
            open(p_fb, "w", encoding="utf-8").write(src)
            print("[OK] Restored sunxi_fb_cursor in dev_fb.c")

    scm = os.path.join(KDIR, ".scmversion")
    open(scm, "w").write("")
    print("[OK] Created empty .scmversion to keep exact 4.9.170 vermagic")


def patch_hdmi_basic_modes():
    """Add stock Allwinner hdmi_basic_mode_tbl fallback so monitors with bad EDID checksums keep 1080p60."""
    p = os.path.join(KDIR, "drivers/video/fbdev/sunxi/disp2/hdmi2/hdmi_core/hdmi_core.c")
    if not os.path.exists(p):
        print("[WARN] hdmi_core.c not found")
        return
    src = open(p, "r", encoding="utf-8", errors="ignore").read()
    if "hdmi_basic_mode_tbl" in src:
        print("[INFO] hdmi_core.c already has hdmi_basic_mode_tbl")
        return

    tbl_anchor = "static struct disp_hdmi_mode hdmi_mode_tbl[] = {"
    tbl_add = """static struct disp_hdmi_mode hdmi_basic_mode_tbl[] = {
\t{DISP_TV_MOD_480P,                HDMI_VIC_720x480P60_16_9,   },
\t{DISP_TV_MOD_576P,                HDMI_VIC_720x576P_16_9,     },
\t{DISP_TV_MOD_720P_50HZ,           HDMI_VIC_1280x720P50,       },
\t{DISP_TV_MOD_720P_60HZ,           HDMI_VIC_1280x720P60,       },
\t{DISP_TV_MOD_1080P_50HZ,          HDMI_VIC_1920x1080P50,      },
\t{DISP_TV_MOD_1080P_60HZ,          HDMI_VIC_1920x1080P60,      },
};

"""
    fn_anchor = """\tLOG_TRACE();

\tif (core->blacklist_sink >= 0) {"""
    fn_repl = """\tLOG_TRACE();

\tif (!core->mode.edid_done) {
\t\tfor (i = 0; i < sizeof(hdmi_basic_mode_tbl) / sizeof(struct disp_hdmi_mode); i++) {
\t\t\tif (hdmi_basic_mode_tbl[i].mode == (enum disp_tv_mode)mode)
\t\t\t\treturn 1;
\t\t}
\t}

\tif (core->blacklist_sink >= 0) {"""
    if tbl_anchor in src and fn_anchor in src:
        src = src.replace(tbl_anchor, tbl_add + tbl_anchor, 1)
        src = src.replace(fn_anchor, fn_repl, 1)
        open(p, "w", encoding="utf-8").write(src)
        print("[OK] Patched hdmi_core.c with stock hdmi_basic_mode_tbl (1080p60 fallback on bad EDID)")
    else:
        print("[WARN] hdmi_core.c anchors not found")


def patch_cpu_gpu_opp():
    """Unlock CPU 312/1416/1512 MHz in cpufreq-dt (post-OF load) and Mali-G31 GPU 312/408/648/700 MHz."""
    p1 = os.path.join(KDIR, "drivers/cpufreq/cpufreq-dt.c")
    if os.path.exists(p1):
        s1 = open(p1, "r", encoding="utf-8", errors="ignore").read()
        if "1512000000UL" not in s1:
            anchor = """\tret = dev_pm_opp_get_opp_count(cpu_dev);
\tif (ret <= 0) {
\t\tdev_dbg(cpu_dev, "OPP table is not ready, deferring probe\\n");
\t\tret = -EPROBE_DEFER;
\t\tgoto out_free_opp;
\t}"""
            add = anchor + """

\t/* H313 extended CPU OPP steps: mild undervolt (-20..-30mV) + 312 MHz idle + 1416/1512 MHz OC */
\tdev_pm_opp_add(cpu_dev, 312000000UL, 850000UL);
\tdev_pm_opp_add(cpu_dev, 1416000000UL, 1120000UL);
\tdev_pm_opp_add(cpu_dev, 1512000000UL, 1160000UL);"""
            if anchor in s1:
                s1 = s1.replace(anchor, add, 1)
                cap_anchor = """\tret = cpufreq_table_validate_and_show(policy, freq_table);
\tif (ret) {
\t\tdev_err(cpu_dev, "%s: invalid frequency table: %d\\n", __func__,
\t\t\tret);
\t\tgoto out_free_cpufreq_table;
\t}"""
                cap_add = cap_anchor + """

\t/* Boot safely at 1344 MHz; 1416/1512 MHz remain selectable via sysfs/SmartPack */
\tif (policy->max > 1344000)
\t\tpolicy->max = 1344000;"""
                if cap_anchor in s1:
                    s1 = s1.replace(cap_anchor, cap_add, 1)
                open(p1, "w", encoding="utf-8").write(s1)
                print("[OK] Patched cpufreq-dt.c: +312/1416/1512 MHz OPPs (safe 1344 MHz boot cap)")
            else:
                print("[WARN] cpufreq-dt.c anchor not found")

    p2 = os.path.join(KDIR, "modules/gpu/mali-bifrost/driver/drivers/gpu/arm/midgard/backend/gpu/mali_kbase_devfreq.c")
    if os.path.exists(p2):
        s2 = open(p2, "r", encoding="utf-8", errors="ignore").read()
        if "648000000UL" not in s2:
            old = "\tdp->polling_ms = 100;"
            new = """\tdp->polling_ms = 50;
\tdev_pm_opp_add(kbdev->dev, 312000000UL, 950000UL);
\tdev_pm_opp_add(kbdev->dev, 408000000UL, 950000UL);
\tdev_pm_opp_add(kbdev->dev, 648000000UL, 950000UL);
\tdev_pm_opp_add(kbdev->dev, 700000000UL, 950000UL);"""
            if old in s2:
                open(p2, "w", encoding="utf-8").write(s2.replace(old, new, 1))
                print("[OK] Patched mali_kbase_devfreq.c: +312/408/648/700 MHz, 50ms poll")


if __name__ == "__main__":
    patch_xpad()
    patch_sunxi_mmc_shutdown()
    patch_ac300_ephy()
    patch_hdmi_basic_modes()
    patch_cpu_gpu_opp()
    patch_mali_js_period()
    patch_revert_orangepi_linux_hacks()
