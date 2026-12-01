# Sample files for guide screenshots (written to /tmp/gfiles). Usage: python3 tools/guides/make-samples.py
import os, random
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from PIL import Image, ImageDraw
D = '/tmp/gfiles'; os.makedirs(D, exist_ok=True)
W, H = A4
def doc(name, pages=3, blank=()):
    c = canvas.Canvas(f'{D}/{name}', pagesize=A4)
    for i in range(1, pages + 1):
        if i not in blank:
            c.setFillColorRGB(.1, .2, .6); c.setFont('Helvetica-Bold', 22); c.drawString(60, H - 80, f'Quotation page {i}')
            c.setFillColorRGB(0, 0, 0); c.setFont('Helvetica', 11)
            for k in range(18): c.drawString(60, H - 120 - k * 16, f'Item {k + 1}: flow meter with stainless steel housing and display')
            c.setStrokeColorRGB(.5, .5, .5)
            for r in range(6): c.line(60, H - 450 - r * 20, 520, H - 450 - r * 20)
            for x in (60, 220, 380, 520): c.line(x, H - 450, x, H - 550)
            c.setFillColorRGB(.9, .3, .1); c.rect(60, 80, 140, 60, fill=1, stroke=0)
        c.setFillColorRGB(0, 0, 0); c.setFont('Helvetica', 9); c.drawCentredString(W / 2, 30, str(i)); c.showPage()
    c.save()
doc('sample.pdf'); doc('long.pdf', 6, blank=(3,)); doc('a.pdf', 1); doc('b.pdf', 2)
for n, col in (('photo1.jpg', (40, 110, 200)), ('photo2.jpg', (200, 90, 40))):
    im = Image.new('RGB', (1600, 1200), col); d = ImageDraw.Draw(im); random.seed(n)
    for _ in range(300): x, y = random.randint(0, 1600), random.randint(0, 1200); d.ellipse((x, y, x + 40, y + 40), fill=tuple(random.randint(0, 255) for _ in range(3)))
    im.save(f'{D}/{n}', quality=92)
im = Image.new('RGB', (900, 300), 'white'); d = ImageDraw.Draw(im); d.line([(60, 200), (200, 80), (300, 220), (420, 90), (560, 210), (800, 120)], fill=(20, 40, 160), width=8); im.save(f'{D}/signature.jpg', quality=92)
frames = []
for k in range(12):
    im = Image.new('RGB', (480, 360), (245, 248, 255)); d = ImageDraw.Draw(im)
    x = 40 + k * 30; d.ellipse((x, 140, x + 80, 220), fill=(230, 90, 40)); d.rectangle((0, 300, 480, 360), fill=(40, 110, 200))
    frames.append(im)
frames[0].save(f'{D}/animation.gif', save_all=True, append_images=frames[1:], duration=100, loop=0)
# PDF with photos and a transparent logo (for Extract Images); no ASCII85 so images are stored like in most real PDFs
from reportlab import rl_config; rl_config.useA85 = 0
logo = Image.new('RGBA', (400, 400), (0, 0, 0, 0)); ImageDraw.Draw(logo).ellipse((20, 20, 380, 380), fill=(230, 90, 40, 255)); logo.save(f'{D}/logo.png')
c = canvas.Canvas(f'{D}/photos.pdf', pagesize=A4)
for i, n in enumerate(('photo1.jpg', 'photo2.jpg')):
    c.setFont('Helvetica-Bold', 22); c.drawString(60, H - 80, f'Product catalogue page {i + 1}')
    c.drawImage(f'{D}/{n}', 60, H - 480, 480, 360); c.drawImage(f'{D}/logo.png', 420, 60, 120, 120, mask='auto'); c.showPage()
c.save()
# US Letter document (for Change Page Size) and a fillable form (for PDF Form Filler)
from reportlab.lib.pagesizes import letter
c = canvas.Canvas(f'{D}/letter.pdf', pagesize=letter); LW, LH = letter
for i in (1, 2):
    c.setFillColorRGB(.1, .2, .6); c.setFont('Helvetica-Bold', 22); c.drawString(60, LH - 80, f'Project report page {i}')
    c.setFillColorRGB(0, 0, 0); c.setFont('Helvetica', 11)
    for k in range(20): c.drawString(60, LH - 120 - k * 16, f'Line {k + 1}: this page was made on US Letter paper (8.5 x 11 inches)')
    c.setFillColorRGB(.9, .3, .1); c.rect(60, 80, 140, 60, fill=1, stroke=0); c.showPage()
c.save()
c = canvas.Canvas(f'{D}/form.pdf', pagesize=A4); f = c.acroForm
c.setFont('Helvetica-Bold', 20); c.drawString(60, H - 70, 'Membership Application Form')
c.setFont('Helvetica', 11)
for k, (lab, nm) in enumerate((('Full name', 'name'), ('Date of birth', 'dob'), ('Mobile number', 'mobile'), ('Email', 'email'), ('City', 'city'))):
    y = H - 130 - k * 45; c.drawString(60, y + 6, lab); f.textfield(name=nm, x=200, y=y, width=300, height=22, borderColor=None, fillColor=None, forceBorder=True)
y = H - 370; c.drawString(60, y + 4, 'Membership type'); f.choice(name='plan', value='Yearly', options=['Monthly', 'Yearly', 'Life'], x=200, y=y, width=150, height=20, forceBorder=True)
y = H - 420; f.checkbox(name='agree', x=60, y=y, size=16, buttonStyle='check', forceBorder=True); c.drawString(85, y + 3, 'I agree to the rules of the club')
c.drawString(60, H - 470, 'Address'); f.textfield(name='address', x=200, y=H - 530, width=300, height=70, fieldFlags='multiline', forceBorder=True)
c.showPage(); c.save()
# Study notes with headings, a list and a table (for PDF to Markdown)
c = canvas.Canvas(f'{D}/notes.pdf', pagesize=A4)
c.setFont('Helvetica-Bold', 22); c.drawString(60, H - 80, 'Indian Rivers: Quick Notes')
c.setFont('Helvetica-Bold', 15); c.drawString(60, H - 125, 'Himalayan rivers')
c.setFont('Helvetica', 11)
for k, t in enumerate(('Fed by snow and rain, so they flow all year.', 'Examples: Ganga, Yamuna, Brahmaputra and Indus.', 'They form large plains as they move down.')):
    c.drawString(72, H - 150 - k * 18, '- ' + t)
c.setFont('Helvetica-Bold', 15); c.drawString(60, H - 225, 'Peninsular rivers')
c.setFont('Helvetica', 11); c.drawString(60, H - 248, 'Mostly fed by rain, so many carry less water in summer.')
rows = (('River', 'Flows into', 'Type'), ('Godavari', 'Bay of Bengal', 'East flowing'), ('Krishna', 'Bay of Bengal', 'East flowing'), ('Narmada', 'Arabian Sea', 'West flowing'))
y0 = H - 290
for r, row in enumerate(rows):
    c.setFont('Helvetica-Bold' if r == 0 else 'Helvetica', 11)
    for k, cell in enumerate(row): c.drawString(68 + k * 150, y0 - r * 22 - 15, cell)
c.setStrokeColorRGB(.4, .4, .4)
for r in range(len(rows) + 1): c.line(60, y0 - r * 22, 510, y0 - r * 22)
for x in (60, 210, 360, 510): c.line(x, y0, x, y0 - len(rows) * 22)
c.setFont('Helvetica', 9); c.drawCentredString(W / 2, 30, '1'); c.showPage(); c.save()
# Account statement with a name, email and phone number (for Redact PDF)
c = canvas.Canvas(f'{D}/statement.pdf', pagesize=A4)
c.setFillColorRGB(.1, .2, .6); c.setFont('Helvetica-Bold', 20); c.drawString(60, H - 70, 'Sample Account Statement')
c.setFillColorRGB(0, 0, 0); c.setFont('Helvetica', 11)
for k, t in enumerate(('Customer: Rahul Sharma', 'Account number: 1234 5678 9012', 'Email: rahul.sharma@example.com', 'Mobile: +91 98765 43210', 'Branch: Pune Main')):
    c.drawString(60, H - 110 - k * 18, t)
c.setFont('Helvetica-Bold', 11)
for k, t in enumerate(('Date', 'Details', 'Amount (Rs)')): c.drawString(60 + k * 160, H - 230, t)
c.setFont('Helvetica', 11)
for r, row in enumerate((('01-10-2026', 'Salary credit', '45,000.00'), ('05-10-2026', 'Electricity bill', '1,250.00'), ('12-10-2026', 'UPI to Rahul Sharma', '2,000.00'), ('20-10-2026', 'Mobile recharge', '299.00'))):
    for k, t in enumerate(row): c.drawString(60 + k * 160, H - 255 - r * 20, t)
c.showPage(); c.save()
# Sticker art with a transparent background (for WhatsApp Sticker Maker)
im = Image.new('RGBA', (800, 800), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
for k in range(8):
    import math; a = k * math.pi / 4; cx, cy = 400 + 200 * math.cos(a), 400 + 200 * math.sin(a)
    d.ellipse((cx - 130, cy - 130, cx + 130, cy + 130), fill=(250, 170, 40, 255))
d.ellipse((250, 250, 550, 550), fill=(200, 70, 30, 255)); d.ellipse((330, 350, 370, 390), fill=(20, 20, 20, 255)); d.ellipse((430, 350, 470, 390), fill=(20, 20, 20, 255))
d.arc((330, 380, 470, 490), 20, 160, fill=(20, 20, 20, 255), width=12); im.save(f'{D}/sticker.png')
# iPhone style HEIC photos (for HEIC to PDF), needs pillow-heif
try:
    import pillow_heif; pillow_heif.register_heif_opener()
    for n in ('photo1', 'photo2'): Image.open(f'{D}/{n}.jpg').save(f'{D}/IMG_{n[-1]}.heic', quality=80)
except ImportError: print('pillow-heif missing: no HEIC samples')
# Photo with camera data and GPS location (for Remove Photo Metadata)
ex = Image.Exif(); ex[0x010F] = 'Samsung'; ex[0x0110] = 'Galaxy M34'; ex[0x0131] = 'M346BXXU3'; ex[0x0132] = '2026:10:05 18:42:10'
ex.get_ifd(0x8769).update({0x9003: '2026:10:05 18:42:10', 0x8827: 200})
ex.get_ifd(0x8825).update({1: 'N', 2: (18.0, 31.0, 12.6), 3: 'E', 4: (73.0, 51.0, 24.3)})
im = Image.open(f'{D}/photo1.jpg'); im.save(f'{D}/IMG_20261005_184210.jpg', quality=92, exif=ex)
# Filled form (for Flatten PDF)
c = canvas.Canvas(f'{D}/form-filled.pdf', pagesize=A4); f = c.acroForm
c.setFont('Helvetica-Bold', 20); c.drawString(60, H - 70, 'Membership Application Form'); c.setFont('Helvetica', 11)
for k, (lab, nm, v) in enumerate((('Full name', 'name', 'Priya Deshmukh'), ('Date of birth', 'dob', '14/03/1996'), ('Mobile number', 'mobile', '98XXXXXX21'), ('City', 'city', 'Pune'))):
    y = H - 130 - k * 45; c.drawString(60, y + 6, lab); f.textfield(name=nm, value=v, x=200, y=y, width=300, height=22, forceBorder=True)
y = H - 330; f.checkbox(name='agree', checked=True, x=60, y=y, size=16, buttonStyle='check', forceBorder=True); c.drawString(85, y + 3, 'I agree to the rules of the club')
c.showPage(); c.save()
# Short WebM video clip (for Video to GIF; WebM because test Chromium has no H.264), needs ffmpeg
import shutil, subprocess
if shutil.which('ffmpeg'):
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'lavfi', '-i', 'testsrc2=size=640x360:rate=25:duration=8', '-c:v', 'libvpx-vp9', '-b:v', '600k', f'{D}/clip.webm'], check=True)
    # Song (for Ringtone Maker, MP3 Cutter) and a video with sound (for Video to MP3)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'lavfi', '-i', "aevalsrc='0.4*sin(2*PI*(220+110*floor(mod(t,4)))*t)*(0.6+0.4*sin(2*PI*0.5*t))':s=44100:d=75", '-ac', '2', '-b:a', '192k', f'{D}/song.mp3'], check=True)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'lavfi', '-i', 'testsrc2=size=640x360:rate=25:duration=12', '-f', 'lavfi', '-i', 'sine=frequency=440:duration=12', '-c:v', 'libvpx-vp9', '-b:v', '600k', '-c:a', 'libopus', '-shortest', f'{D}/lecture.webm'], check=True)
# SVG samples (svg-to-png guide)
open(f'{D}/logo.svg', 'w').write('<svg xmlns="http://www.w3.org/2000/svg" width="240" height="240" viewBox="0 0 240 240"><circle cx="120" cy="120" r="110" fill="#e65a28"/><path d="M70 80h100l-70 80h70" fill="none" stroke="#fff" stroke-width="18" stroke-linejoin="round" stroke-linecap="round"/></svg>')
open(f'{D}/badge.svg', 'w').write('<svg xmlns="http://www.w3.org/2000/svg" width="320" height="200" viewBox="0 0 320 200"><rect x="10" y="10" width="300" height="180" rx="28" fill="#1f5fbf"/><polygon points="160,40 185,95 245,100 200,138 214,180 160,155 106,180 120,138 75,100 135,95" fill="#ffd34d"/></svg>')
# AVIF, HTML and TXT samples (avif-to-jpg, html-to-pdf, txt-to-pdf guides)
for n in ('photo1', 'photo2'): Image.open(f'{D}/{n}.jpg').save(f'{D}/product-{n[-1]}.avif', quality=70)
open(f'{D}/fee-receipt.html', 'w').write('<!doctype html><html><head><meta charset="utf-8"><title>Fee receipt</title><style>body{font-family:sans-serif}</style></head><body><nav>Home | Login</nav><h1>Sunrise Public School</h1><h2>Fee receipt, Term 2</h2><p>Student: <b>Asha Patil</b>, Class 7 B</p><table border="1"><tr><th>Item</th><th>Amount (Rs)</th></tr><tr><td>Tuition fee</td><td>12,000</td></tr><tr><td>Library fee</td><td>500</td></tr><tr><td><b>Total</b></td><td><b>12,500</b></td></tr></table><p>Paid online. Keep this receipt for your records.</p><ul><li>Next due date: as per school notice</li><li>Contact the school office for questions</li></ul></body></html>')
open(f'{D}/meeting-notes.txt', 'w', encoding='utf-8').write('Society meeting notes\n\nDate: Sunday, 10 am\nPlace: Clubhouse\n\n1. Water tank cleaning next month\n2. New CCTV camera at the gate\n3. Parking stickers for all flats\n\nNext meeting: first Sunday of the month\n')
# CSV sample (csv-to-pdf guide)
open(f'{D}/bank-statement.csv', 'w', encoding='utf-8').write('Date,Description,Ref No,Debit,Credit,Balance,Branch,Mode\n' + ''.join(f'{d:02d}-11-2026,{t},REF{1000+d},{dr},{cr},{50000+d*137},Pune Main,{m}\n' for d, t, dr, cr, m in [(1,'Salary credit','','45000','NEFT'),(3,'Electricity bill','1850','','UPI'),(5,'Grocery store','2340','','Card'),(8,'Mobile recharge','299','','UPI'),(12,'Rent transfer','15000','','IMPS'),(15,'Interest credit','','212','Auto'),(18,'Fuel','1500','','Card'),(22,'Insurance premium','3200','','NACH'),(26,'Refund','','650','UPI'),(29,'ATM cash','5000','','ATM')]))
# WAV and WhatsApp style OPUS samples (wav-to-mp3, whatsapp audio guides), needs ffmpeg
if shutil.which('ffmpeg'):
    for n, f in (('interview-recording.wav', 300), ('band-practice.wav', 440)):
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'lavfi', '-i', f"aevalsrc='0.4*sin(2*PI*({f}+60*floor(mod(t,3)))*t)':s=44100:d=40", '-ac', '2', '-c:a', 'pcm_s16le', f'{D}/{n}'], check=True)
    for n in ('PTT-20261121-WA0004.opus', 'PTT-20261122-WA0011.opus'):
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'lavfi', '-i', "aevalsrc='0.4*sin(2*PI*(180+40*floor(mod(t,2)))*t)':s=48000:d=25", '-ac', '1', '-c:a', 'libopus', '-b:a', '24k', '-f', 'ogg', f'{D}/{n}'], check=True)
# ZIP with scans and a PDF (zip-to-pdf guide) and an RTF letter (rtf-to-pdf guide)
import zipfile
with zipfile.ZipFile(f'{D}/documents.zip', 'w') as z:
    z.write(f'{D}/photo1.jpg', 'scan-page1.jpg'); z.write(f'{D}/photo2.jpg', 'scan-page2.jpg'); z.write(f'{D}/letter.pdf', 'scan-page10.pdf'); z.writestr('readme.docx', 'not used')
open(f'{D}/leave-application.rtf', 'w', encoding='ascii').write(r"{\rtf1\ansi\deff0{\fonttbl{\f0 Arial;}}\f0\fs24 {\b Leave Application}\par\par To,\par The Principal,\par Sunrise Public School, Pune\par\par {\b Subject:} Leave for two days\par\par Respected Sir/Madam,\par I request leave on 12 and 13 December because I have to attend a family function. I will complete the missed work after I return.\par\par {\i Thanking you,}\par Asha Patil, Class 7 B\par}")
# OGG samples (ogg-to-mp3 guide), a sideways photo (rotate-image guide) and an ODT letter (odt-to-pdf guide)
if shutil.which('ffmpeg'):
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'lavfi', '-i', "aevalsrc='0.4*sin(2*PI*(260+90*floor(mod(t,2)))*t)':s=44100:d=45", '-ac', '2', '-c:a', 'libvorbis', '-q:a', '5', f'{D}/game-music.ogg'], check=True)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'lavfi', '-i', "aevalsrc='0.4*sin(2*PI*(200+50*floor(mod(t,2)))*t)':s=48000:d=30", '-ac', '1', '-c:a', 'libopus', '-b:a', '32k', f'{D}/audio_2026-11-28_19-04-11.ogg'], check=True)
im = Image.new('RGB', (1600, 1200), (250, 246, 238)); d = ImageDraw.Draw(im)
d.rectangle((0, 900, 1600, 1200), fill=(60, 140, 70)); d.ellipse((1250, 90, 1450, 290), fill=(250, 190, 40))
d.polygon([(300, 900), (600, 450), (900, 900)], fill=(120, 90, 70)); d.polygon([(700, 900), (1050, 380), (1400, 900)], fill=(90, 70, 60))
im.rotate(90, expand=True).save(f'{D}/IMG_20261128_103512.jpg', quality=90)
odt_content = ('<?xml version="1.0" encoding="UTF-8"?><office:document-content xmlns:office="urn:oasis:names:tc:opendocument:xmlns:office:1.0" xmlns:style="urn:oasis:names:tc:opendocument:xmlns:style:1.0" xmlns:text="urn:oasis:names:tc:opendocument:xmlns:text:1.0" xmlns:table="urn:oasis:names:tc:opendocument:xmlns:table:1.0" xmlns:fo="urn:oasis:names:tc:opendocument:xmlns:xsl-fo-compatible:1.0" office:version="1.3">'
  '<office:automatic-styles><style:style style:name="B" style:family="text"><style:text-properties fo:font-weight="bold"/></style:style></office:automatic-styles><office:body><office:text>'
  '<text:h text:outline-level="1">Request for Bank Statement</text:h><text:p>To,</text:p><text:p>The Branch Manager,</text:p><text:p>Pune Main Branch</text:p>'
  '<text:p><text:span text:style-name="B">Subject:</text:span> Statement for the last six months</text:p>'
  '<text:p>Respected Sir/Madam, I hold a savings account in your branch. Please issue my account statement for the last six months. The details are below.</text:p>'
  '<table:table table:name="T1"><table:table-column table:number-columns-repeated="2"/>'
  + ''.join(f'<table:table-row><table:table-cell><text:p>{a}</text:p></table:table-cell><table:table-cell><text:p>{b}</text:p></table:table-cell></table:table-row>' for a, b in (('Name', 'Rahul Deshmukh'), ('Account type', 'Savings'), ('Period', 'June to November 2026'), ('Purpose', 'Loan application')))
  + '</table:table><text:list><text:list-item><text:p>Copy of ID attached</text:p></text:list-item><text:list-item><text:p>Signature on the printed copy</text:p></text:list-item></text:list>'
  '<text:p>Thanking you,</text:p><text:p>Rahul Deshmukh</text:p></office:text></office:body></office:document-content>')
with zipfile.ZipFile(f'{D}/bank-letter.odt', 'w') as z:
    z.writestr(zipfile.ZipInfo('mimetype'), 'application/vnd.oasis.opendocument.text')
    z.writestr('content.xml', odt_content, zipfile.ZIP_DEFLATED)
    z.writestr('META-INF/manifest.xml', '<?xml version="1.0" encoding="UTF-8"?><manifest:manifest xmlns:manifest="urn:oasis:names:tc:opendocument:xmlns:manifest:1.0" manifest:version="1.3"><manifest:file-entry manifest:full-path="/" manifest:media-type="application/vnd.oasis.opendocument.text"/><manifest:file-entry manifest:full-path="content.xml" manifest:media-type="text/xml"/></manifest:manifest>', zipfile.ZIP_DEFLATED)
print('samples in', D, sorted(os.listdir(D)))
# BMP scans (for BMP to JPG)
for n in ('scan01', 'scan02'): Image.open(f'{D}/photo1.jpg' if n == 'scan01' else f'{D}/photo2.jpg').save(f'{D}/{n}.bmp')
