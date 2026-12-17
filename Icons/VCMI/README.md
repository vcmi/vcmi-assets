# VCMI Icon

## Workflow
The icon is based on an image created using the Stable Diffusion model available under https://text2img.org/, which has been trained using the LAION-5B data set and which is free to use.

The following prompt was used:

```
game icon showing a medieval shield, azure blue medieval heater shield showing a golden heraldic lion with a silver border with rivets, white background, trending on ArtStation, simple background, 3d render, icon for a fantasy game
```

The resulting image was upscaled and edited using GIMP and Inkscape. The shield was later repaired at high resolution to remove damaged edges and inconsistent details while preserving the original design. The VCMI wordmark was rebuilt as vector artwork.

The current editable sources are stored in `04 Final version`:

* `vcmiclient-shield.2048x2048.png` - repaired high-resolution shield
* `vcmiclient-wordmark.svg` - vector VCMI wordmark
* `vcmiclient-logo-source.svg` - editable composition referencing the two files above
* `vcmiclient.svg` - self-contained final logo for distribution

Canonical PNG exports from 16x16 through 2048x2048 are kept alongside the sources. The small exports are generated and reviewed separately to keep the logo readable at application-icon sizes.

The numbered PNG files and the XCF files document the original 2023 design process. They are retained as project history, but are no longer the source of the current production logo.

The .ico file has been created in GIMP by opening the various icon sizes as layers and exporting the file.

The .icns file has been created using [icnsutil](https://pypi.org/project/icnsutil/) and can be previewed using the [icnsutil viewer](https://relikd.github.io/icnsutil/html/viewer.html)

```
icnsutil c -f vcmi.icns vcmiclient.16x16.png vcmiclient.32x32.png vcmiclient.48x48.png vcmiclient.128x128.png vcmiclient.256x256.png vcmiclient.512x512.png vcmiclient.1024x1024.png --toc
```

## List of icon assets used by VCMI
* android/vcmi-app/src/main/res/mipmap-{m,h,xh,xxh,xxxh}dpi/ic_launcher.png
* clientapp/icons/vcmiclient.{res}x{res}.png
* clientapp/icons/vcmiclient.svg
* clientapp/ios/Images.xcassets/AppIcon.appiconset/Icon-App-{res}x{res}@{scale_factor}x.png
* clientapp/ios/vcmi_logo.png
* clientapp/icons/vcmi.ico
* launcher/icons/menu-game.png
* launcher/VCMI_launcher.ico
* Mods/vcmi/Content/Sprites{,2x,3x,4x}/mapFormatIcons/vcmi1.png
* osx/vcmi.icns
