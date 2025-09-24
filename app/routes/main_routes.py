from flask import Blueprint, render_template, url_for
import qrcode
from PIL import Image

main_bp =  Blueprint('main',__name__)

@main_bp.route('/home')
def index():
    # Gera o QRCode
    qr = qrcode.QRCode(
        version=1,box_size=10, border=5
    )
    qr.add_data(url_for('/search.search', _external=True))
    qr.make(fit=True)
    qr_image = qr.make_image(fill='black',back_color='white')
    qr_image.save('app/static/qr_code.png')

    return render_template('index.html')