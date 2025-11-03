import hid

VENDOR_ID = 0x1E7D
PRODUCT_ID = 0x311A  # Vulcan TKL Pro

def find_vulcan_tkl():
    devices = hid.enumerate()
    vulcan_devices = []

    for d in devices:
        if d['vendor_id'] == VENDOR_ID and d['product_id'] == PRODUCT_ID:
            vulcan_devices.append(d)

    return vulcan_devices

if __name__ == "__main__":
    vulcan_devices = find_vulcan_tkl()
    if not vulcan_devices:
        print("No ROCCAT Vulcan TKL Pro detected.")
    else:
        print(f"Found {len(vulcan_devices)} ROCCAT Vulcan TKL Pro device(s)")
       