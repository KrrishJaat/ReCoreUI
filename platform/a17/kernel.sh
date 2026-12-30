[ -f "$SCRPATH/img/boot.img" ] || ERROR_EXIT "boot.img not found - add the custom kernel images to platform/a17/img/ (see README.md there)"

mkdir -p "$DIROUT"

cp -f "$SCRPATH/img/boot.img" "$DIROUT/"
[ -f "$SCRPATH/img/dtbo.img" ]        && cp -f "$SCRPATH/img/dtbo.img" "$DIROUT/"
[ -f "$SCRPATH/img/vbmeta.img" ]      && cp -f "$SCRPATH/img/vbmeta.img" "$DIROUT/"
[ -f "$SCRPATH/img/vendor_boot.img" ] && cp -f "$SCRPATH/img/vendor_boot.img" "$DIROUT/"
