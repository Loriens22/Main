import io
from PIL import Image
def png(a): b = io.BytesIO(); Image.fromarray(a).save(b, 'PNG'); return b.getvalue()
