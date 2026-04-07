from oqs import Signature

# Post-quantum firmware signing using Dilithium
with Signature("Dilithium2") as sig:
    public_key = sig.generate_keypair()

    with open("firmware.bin", "rb") as f:
        firmware = f.read()

    signature = sig.sign(firmware)

    with open("firmware.sig", "wb") as f:
        f.write(signature)

    with open("public.key", "wb") as f:
        f.write(public_key)

print("✅ Firmware signed successfully")
