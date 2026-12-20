import sys
from PIL import Image
pre, idxs, out = sys.argv[1], sys.argv[2].split(','), sys.argv[3]
ims = [Image.open(f'{pre}_0{i}.jpg').resize((540, 675)) for i in idxs]
sh = Image.new('RGB', (540 * len(ims) + 10 * (len(ims) - 1), 675), 'white')
for k, im in enumerate(ims): sh.paste(im, (k * 550, 0))
sh.save(out)
