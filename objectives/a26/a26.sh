# Galaxy A26 5G config
CODENAME="a26"
PLATFORM="sm6125"

# Source firmware details for download (latest stock firmware of the device itself;
# leave PORT_FIRMWARE empty to let the downloader fetch the newest version)
MODEL="SM-A266B"
CSC="BOG"
# PORT_FIRMWARE=""

# Stock firmware details for download
STOCK_MODEL="SM-A266B"
STOCK_CSC="BOG"

# Extra firmware (Optional) details for download
# EXTRA_MODEL=""
# EXTRA_CSC=""
# EXTRA_FIRMWARE=""

# Output
FILESYSTEM="erofs"

#
# Values below follow the Galaxy A12s objective as template.
# Review against the device's stock settings before shipping a release.
#

###
DEVICE_MODEL_NAME="Galaxy A26 5G"                 # Brand name from settings config
# DEVICE_SIOP_POLICY_FILENAME=""                # Mantém o valor da stock (auto-gerado)
DEVICE_USE_STOCK_BASE="false"
RECORE_CODENAME="a26"

### Display
DEVICE_DISPLAY_HFR_MODE="1"                   # High Frame Rate Mode (1=120Hz)
DEVICE_HAVE_HIGH_REFRESH_RATE="true"              # Device have high refresh rate or not
DEVICE_DISPLAY_REFRESH_RATE_VALUES_HZ="60,120"      # Supported rates by display (e.g., 60,120)
DEVICE_DEFAULT_REFRESH_RATE="120"                # Initial boot refresh rate
DEVICE_HAVE_QHD_PANEL="false"                      # True if QHD display device
DEVICE_HAVE_AMOLED_DISPLAY="true"                 # True if amoled display device
DEVICE_AUTO_BRIGHTNESS_LEVEL="2"               # Light sensor behavior
DEVICE_MDNIE_MODE="0"                          # Samsung mDnie color profile

###
SOURCE_HAVE_ESIM_SUPPORT="false"
DEVICE_HAVE_ESIM_SUPPORT="false"

### Audio
DEVICE_HAVE_DUAL_SPEAKER="false"                   # true for Stereo, false for Mono

### Extra features
DEVICE_HAVE_SPEN_SUPPORT="false"                   # Device have SPen support
DEVICE_HAVE_ESIM_SUPPORT="false"                   # Device have esim support
DEVICE_HAVE_NPU="false"                            # Device have NPU

### Build Properties
DEVICE_FIRST_API_VERSION="15"                  # ro.vendor.build.version.release
DEVICE_FIRST_SDK_VERSION="35"                  # ro.vendor.build.version.sdk
# A26 uses its OWN stock firmware as the base (MODEL == STOCK_MODEL), so the
# firmware's native VNDK is already correct. Do NOT force a higher VNDK here:
# the build patches in com.android.vndk.v<DEVICE_VNDK_VERSION>.apex from
# blobs/vndk/v<N>/, and the repo only ships up to v33. Leave it empty to
# keep the stock VNDK (33 on this firmware) and skip the apex patch entirely.
DEVICE_VNDK_VERSION="33"
DEVICE_SINGLE_SYSTEM_IMAGE="essi"                 # ro.product.system.device

### External
DEVICE_FINGERPRINT_SENSOR_TYPE="capacitive_powerkey_phone"             # Biometric sensor type
# DEVICE_HAVE_LEGACY_FACE_HAL=""                # Have legacy Samsung 2.0 biometric face libraries
