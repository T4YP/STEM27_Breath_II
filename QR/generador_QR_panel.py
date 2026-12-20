import sys, qrcode
from qrcode.image.styledpil import StyledPilImage
from qrcode.image.styles.moduledrawers import GappedSquareModuleDrawer
from qrcode.image.styles.colormasks import SolidFillColorMask
from PIL import Image
url, logo_path, out = sys.argv[1:4]
qr = qrcode.QRCode(version=None, error_correction=qrcode.constants.ERROR_CORRECT_H, box_size=10, border=4)
qr.add_data(url); qr.make(fit=True)
img = qr.make_image(image_factory=StyledPilImage, module_drawer=GappedSquareModuleDrawer(),
                    color_mask=SolidFillColorMask(back_color=(255, 255, 255), front_color=(0, 0, 0))).convert('RGB')
W, H = img.size
logo = Image.open(logo_path).convert('RGBA')
lado = W // 4
logo.thumbnail((lado, lado), Image.Resampling.LANCZOS)          # sin deformar
fondo = Image.new('RGB', (lado, lado), 'white')
fondo.paste(logo, ((lado - logo.width) // 2, (lado - logo.height) // 2), logo)
img.paste(fondo, ((W - lado) // 2, (H - lado) // 2))
img.save(out); print(out, img.size)
