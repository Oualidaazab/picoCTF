from gmpy2 import iroot
from binascii import unhexlify
# Public key 
n = 70736025239265239976315088690174594021646654881626421461009089480870633400973
# Cipher text 
c=28822365203577929536184039125870638440692316100772583657817939349051546473185

e =3

for k in range(0, 2000000):
    m, exact = iroot(c + k * n, e) 
    if not exact:
        continue

    hex_m = hex(m)[2:]
    if len(hex_m) % 2:
        hex_m = "0" + hex_m

    try:
        msg = unhexlify(hex_m)

        print("[+] Message found:")
        print(msg.decode(errors="ignore"))
        break
    except:
        pass
