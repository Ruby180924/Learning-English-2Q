import glob,os
from PIL import Image
for f in glob.glob('tho/b_*.png'):
    n=os.path.basename(f)[2:-4]; Image.open(f).convert('RGB').resize((546,1064),Image.LANCZOS).save(f'web/anh/{n}.webp',quality=82,method=5)
print(len(glob.glob('web/anh/*.webp')))
