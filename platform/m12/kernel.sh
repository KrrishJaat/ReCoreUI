[ -f "$SCRPATH/img/boot.img" ] || ERROR_EXIT "boot.img not found in platform/m12/img"
[ -f "$SCRPATH/img/dtbo.img" ] || ERROR_EXIT "dtbo.img not found in platform/m12/img"
[ -f "$SCRPATH/img/vbmeta.img" ] || ERROR_EXIT "vbmeta.img not found in platform/m12/img"

mkdir -p "$DIROUT" && cp -f "$SCRPATH/img/boot.img" "$SCRPATH/img/dtbo.img" "$SCRPATH/img/vbmeta.img" "$DIROUT/"

if [ -f "$SCRPATH/img/vendor_boot.img" ]; then
    cp -f "$SCRPATH/img/vendor_boot.img" "$DIROUT/"
fi
