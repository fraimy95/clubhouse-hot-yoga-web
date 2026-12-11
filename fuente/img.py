import sys,os
from PIL import Image, ImageOps, ImageEnhance
src='/mnt/user-data/uploads/Downloads/'
out=sys.argv[1]; os.makedirs(out,exist_ok=True)
m={'PHOTO-2026-12-08-16-18-28 3.jpg':'hot-yoga-cabarete-clase',
'PHOTO-2026-12-08-16-15-38 2.jpg':'hot-yoga-cabarete-arco-de-pie',
'PHOTO-2026-12-08-16-15-38 4.jpg':'hot-yoga-encuentro-estudio',
'PHOTO-2026-12-08-16-15-38 6.jpg':'hot-yoga-26-postura-silla',
'PHOTO-2026-12-08-16-15-38.jpg':'hot-yoga-26-manos-a-pies',
'PHOTO-2026-12-08-16-18-28 2.jpg':'yin-yoga-cabarete-relajacion',
'PHOTO-2026-12-08-16-18-28.jpg':'hot-yoga-cabarete-camello',
'PHOTO-2026-12-08-16-15-38 3.jpg':'hot-yoga-cabarete-grupo',
'PHOTO-2026-12-08-16-15-38 5.jpg':'hot-yoga-cabarete-espejos',
'PHOTO-2026-12-08-16-15-39.jpg':'hot-yoga-26-flexion-adelante',
'PHOTO-2026-12-08-16-15-38 8.jpg':'hot-yoga-cabarete-respiracion',
}
for f,n in m.items():
    im=ImageOps.exif_transpose(Image.open(src+f)).convert('RGB')
    im=ImageEnhance.Contrast(im).enhance(1.08); im=ImageEnhance.Color(im).enhance(1.12); im=ImageEnhance.Sharpness(im).enhance(1.15)
    for w in (1600,800):
        if im.width<w and w==1600: w=im.width
        r=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS)
        r.save(f'{out}/{n}-{w}.webp','WEBP',quality=72,method=6)
    print(n,im.size)
# og image
im=ImageOps.exif_transpose(Image.open(src+'PHOTO-2026-12-08-16-18-28 3.jpg')).convert('RGB')
im=ImageOps.fit(im,(1200,630),Image.LANCZOS); im.save(f'{out}/og-hot-yoga-cabarete.jpg',quality=80,optimize=True,progressive=True)
