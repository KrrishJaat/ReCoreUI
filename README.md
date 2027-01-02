<div align="center">

![YAMUZI UI 9.0 — Galaxy A12s](recore/misc/bootlogo/yamuzi_logo.png)

# YAMUZI UI

**A clean and optimized port ROM delivering flagship features, smooth performance, and a stable daily experience — Based on One UI 9**

</div>

## About YAMUZI UI

YAMUZI UI is a refined One UI port framework built for stability, modularity, and performance.
It automatically adapts and patches supported Samsung firmware builds while maintaining stability, performance, and feature richness.

Simply choose your device objective and YAMUZI UI handles the rest.

### Project Aim

To provide a modular, device-adaptive One UI port framework that can patch supported Samsung firmware builds and generate a flashable ROM package with minimal manual intervention.

---

## 📱 Supported Devices

| Device | Model | Chipset | Codename | Objective |
| --- | --- | --- | --- | --- |
| Galaxy A12s | SM-A127M | Exynos 850 | `a12s` | `objectives/a12s-a17`, `objectives/a12s-a26`, `objectives/a12s-a36`, `objectives/a12s-a37` |
| Galaxy M12 | SM-M127F | Exynos 850 | `m12` | `objectives/m12` |

> **Port bases:** `SM-A176B` (A17 5G), `SM-A266B` (A26 5G), `SM-A366E` (A36 5G), `SM-A376B` (A37 5G), `SM-S948B` (S25 5G) · **Extra firmware:** `SM-S948B`

---

## ✨ Features

### AI
- Selected AI features inspired by flagship Galaxy devices.

### Misc
- Selected flagship features
- Battery health and charging cycles info
- Multiuser support enabled
- Dialogue booster AI in sound
- Fullscreen wallpaper on Always On Display
- Adaptive color tone
- Outdoor mode
- Custom font support
- Official status in device information
- Modular debloat system
- Bluetooth library patched
- Samsung encryption removed
- Fixed Knox apps (Secure Folder, Secure WiFi, Private Share, Health etc)
- Fixed Samsung wearables
- Disabled secure screenshot detection
- Fixed SmartView
- Unlimited Google Photos storage with original quality
- Enables some hidden device features
- And many more!

\* DeX via HDMI not available for devices without USB-C DP support

### CSC Features
- Network speed meter
- AppLock support
- Data usage display on notification shade
- App blocker and permission manager
- AltZlife
- Native call recording
- And many more

---

## 🔧 Building

```bash
sudo ./build.sh a12s
```

Kernel images (`boot.img`, `dtbo.img`, `vbmeta.img`) for each device live in `platform/<device>/img/`.
Firmwares (stock, port base, extra) are downloaded automatically according to `objectives/<device>/<device>.sh`.

---

## Special Thanks

This project wouldn't be possible without the incredible work of:

- **[Salvo Giangreco](https://github.com/salvogiangri)** - The man behind the **[UN1CA](https://github.com/salvogiangri/UN1CA)** project and a true leader in the Samsung community. The initial ideas and inspiration that influenced early One UI port development.
- **[SameerAlSahab](https://github.com/SameerAlSahab)** - The initial ideas and inspiration behind the original framework of [AstroROM](https://github.com/SameerAlSahab/ProjectAstro).
- **[BlassGO](https://github.com/BlassGO)** - For his Dynamic Installer.
- **[Danda420](https://github.com/Danda420)** - For his genfscontexts.
- **[jesec](https://github.com/jesec)** - For samfirm.js, which we use to download the latest firmwares.
- **[3arthur6](https://github.com/3arthur6)** - For bluetooth library patcher.
- **[soulr344](https://github.com/soulr344/OMCDecoder)** - For omc decoder.
- **[Pritam](https://github.com/nostalgiceagle)** - For fp patch and helping us to boot 8.5 on exynos 1330.
- **[Hunter](https://github.com/devhunter1)** - For Exynos 1330 [Kernel](https://github.com/devhunter1/android_kernel_samsung_s5e8535).
- **Thanks to Testers too**

---

## Licensing

This project is licensed under the **MIT License** - see the [LICENSE](LICENSE) file for details.
This project includes modifications based on the original framework by Sameer Al Sahab.

- **[android-tools](https://github.com/nmeum/android-tools)** - Licensed under Apache License 2.0
- **[apktool](https://github.com/iBotPeaches/Apktool)** - Licensed under Apache License 2.0
- **[erofs-utils](https://github.com/sekaiacg/erofs-utils)** - Dual licensed (GPL-2.0, Apache-2.0)
- **[platform_build](https://android.googlesource.com/platform/build)** - Licensed under Apache License 2.0
- **[smali](https://github.com/google/smali)** - Licensed under BSD 3-Clause License
- **[e2fsprogs](https://github.com/tytso/e2fsprogs)** - Licensed under GPL-2.0 / LGPL-2.1

---

## Contributing

Contributors are welcome!

---

## Disclaimer

This is an independent project and is not affiliated with or endorsed by Samsung Electronics or Google. All trademarks belong to their respective owners.

---

<div align="center">

*If YAMUZI UI helped you, consider supporting the project*

</div>
