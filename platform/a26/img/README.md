# Custom kernel images for Galaxy A26 5G (SM-A266B)
#
# Place the HiggsBoson kernel images in this directory:
#   - boot.img        (required)
#   - dtbo.img        (required)
#   - vbmeta.img      (required)
#   - vendor_boot.img (optional, copied if present)
#
# kernel.sh copies these into the ROM output (DIROUT).
# The build fails if any required file is missing.
#
# NOTE: The current files here are the HiggsBoson images from the Galaxy A12s,
# copied as a placeholder so the build has a valid kernel to start from.
# Replace them with the A26 5G (SM6125) HiggsBoson kernel images before
# shipping a release.
