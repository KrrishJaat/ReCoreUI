LOG_BEGIN "- Adding YAMUZI UI BootLogo"

# Replace Samsung's boot/shutdown logos with the YAMUZI brand logo so the ROM
# boots and powers off with YAMUZI branding instead of stock Samsung.
ADD "system" "$RECOREUI/recore/misc/bootlogo/yamuzi_logo.png" "media/yamuzi_bootlogo.png" "YAMUZI BootLogo"

# Remove the stock Samsung logos so the YAMUZI branding is the one shown.
REMOVE "system" "media/bootsamsung.qmg"
REMOVE "system" "media/bootsamsungloop.qmg"
REMOVE "system" "media/shutdown.qmg"

LOG_END "YAMUZI UI BootLogo added"
