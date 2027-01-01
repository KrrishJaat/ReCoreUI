# Galaxy A12s port (Base A36 5G)
CODENAME="a12s"
PLATFORM="ex_850"

# Stock firmware details for download
STOCK_MODEL="SM-A127M"
STOCK_CSC="ZTO"

# Source firmware details for download
MODEL="SM-A366E"
CSC="ZTO"
PORT_FIRMWARE=""

# Extra firmware (Optional) details for download
EXTRA_MODEL="SM-S948B"
EXTRA_CSC="ZTO"
EXTRA_FIRMWARE="S948BXXS4AZHM/S948BOWO4AZHM/S948BXXS4AZHM"

# Output
FILESYSTEM="erofs"

# Optional extra debloat. Add exact app directory names from the size report.
# Removing an app also removes its functionality. Leave empty to keep defaults.
DEVICE_EXTRA_BLOAT_TARGETS=(
    "SamsungSmartSuggestions"
    "Velvet"
    "Chrome"
    "Duo"
    "MediaSearch"
    "OCRDataProvider"
)


#
# The following values are auto genarated by auto_gen.sh.
# Manually uncomment and set values here to override default stock values.
#

###
DEVICE_MODEL_NAME="Galaxy A12s"                          # Brand name from settings config
# DEVICE_SIOP_POLICY_FILENAME=""                # Mantém o valor da stock (auto-gerado)
DEVICE_USE_STOCK_BASE="false"
RECORE_CODENAME="a12s"

### Display
DEVICE_DISPLAY_HFR_MODE="0"                   # High Frame Rate Mode (0=60Hz)
DEVICE_HAVE_HIGH_REFRESH_RATE="false"              # Device have high refresh rate or not
DEVICE_DISPLAY_REFRESH_RATE_VALUES_HZ="60"      # Supported rates by display (e.g., 60,120)
DEVICE_DEFAULT_REFRESH_RATE="60"                # Initial boot refresh rate
DEVICE_HAVE_QHD_PANEL="false"                      # True if QHD display device
DEVICE_HAVE_AMOLED_DISPLAY="false"                 # True if amoled display device
DEVICE_AUTO_BRIGHTNESS_LEVEL="2"               # Light sensor behavior
DEVICE_MDNIE_MODE="0"                          # Samsung mDnie color profile

###
SOURCE_HAVE_ESIM_SUPPORT="true"
DEVICE_HAVE_ESIM_SUPPORT="false"

### Audio
DEVICE_HAVE_DUAL_SPEAKER="false"                   # true for Stereo, false for Mono

### Extra features
DEVICE_HAVE_SPEN_SUPPORT="false"                   # Device have SPen support
DEVICE_HAVE_ESIM_SUPPORT="false"                   # Device have esim support
DEVICE_HAVE_NPU="false"                            # Device have NPU

### Build Properties
DEVICE_FIRST_API_VERSION="11"                   # ro.vendor.build.version.release
DEVICE_FIRST_SDK_VERSION="30"                   # ro.vendor.build.version.sdk
DEVICE_VNDK_VERSION="30"                      # VNDK version
DEVICE_SINGLE_SYSTEM_IMAGE="essi"                 # ro.product.system.device

### External
DEVICE_FINGERPRINT_SENSOR_TYPE="capacitive_powerkey_phone"             # Biometric sensor type
# DEVICE_HAVE_LEGACY_FACE_HAL=""                # Have legacy Samsung 2.0 biometric face libraries
