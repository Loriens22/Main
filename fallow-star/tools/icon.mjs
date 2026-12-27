// node tools/icon.mjs PICTURE.png : the badge in the sizes a home screen asks for
import sharp from 'sharp'; const src = process.argv[2], out = new URL('../public/', import.meta.url).pathname, q = { compressionLevel: 9, palette: true, quality: 92 };
for (const n of [512, 192, 180]) await sharp(src).extract({ left: 62, top: 62, width: 900, height: 900 }).resize(n, n, { kernel: 'lanczos3' }).png(q).toFile(`${out}icon-${n}.png`);
await sharp(src).resize(512, 512, { kernel: 'lanczos3' }).png(q).toFile(out + 'icon-mask.png');
