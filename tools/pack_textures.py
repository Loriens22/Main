"""All PBR sets -> three KTX2 array textures (albedo, normal, cavity/rough/metal). usage: pack_textures.py SRC OUT SIZE KTXBIN"""
import sys, os, glob, json, subprocess
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
src, out, size, ktx = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4]
names = sorted(os.path.basename(f)[:-6] for f in glob.glob(src + '/*_a.png')); tmp = f'{out}/tmp{size}'; os.makedirs(tmp, exist_ok=True); json.dump(names, open(out + '/index.json', 'w'))
def pre(n):
    for k in 'ano':
        im = Image.open(f'{src}/{n}_{k}.png').convert('RGB'); im = im if im.size[0] == size else im.resize((size, size), Image.LANCZOS); im.save(f'{tmp}/{n}_{k}.png', compress_level=1)
with ThreadPoolExecutor(4) as ex: list(ex.map(pre, names))
def enc(k):
    f = [f'{tmp}/{n}_{k}.png' for n in names]; a = [ktx, 'create', '--layers', str(len(f)), '--generate-mipmap', '--mipmap-wrap', 'wrap', '--encode', 'basis-lz', '--clevel', '2', '--qlevel', '220' if k == 'a' else '200']
    a += ['--format', 'R8G8B8_SRGB', '--assign-tf', 'srgb'] if k == 'a' else ['--format', 'R8G8B8_UNORM', '--assign-tf', 'linear'] + (['--normal-mode', '--normalize'] if k == 'n' else [])
    r = subprocess.run(a + f + [f'{out}/{k}{size}.ktx2'], capture_output=True, text=True); print(k, r.returncode, r.stderr[-400:], os.path.getsize(f'{out}/{k}{size}.ktx2') // 1024, 'KB', flush=True)
for k in 'ano': enc(k)
