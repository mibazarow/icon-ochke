import struct, zlib

def create_png(width, height, pixels_fn):
    def chunk(name, data):
        c = struct.pack('>I', len(data)) + name + data
        return c + struct.pack('>I', zlib.crc32(name + data) & 0xffffffff)
    ihdr = struct.pack('>IIBBBBB', width, height, 8, 2, 0, 0, 0)
    rows = []
    for y in range(height):
        row = b'\x00'
        for x in range(width):
            r, g, b = pixels_fn(x, y, width, height)
            row += bytes([r, g, b])
        rows.append(row)
    idat = zlib.compress(b''.join(rows))
    sig = b'\x89PNG\r\n\x1a\n'
    return sig + chunk(b'IHDR', ihdr) + chunk(b'IDAT', idat) + chunk(b'IEND', b'')

def draw(x, y, w, h):
    cx, cy, r = w//2, h//2, int(w * 0.42)
    dx, dy = x - cx, y - cy
    dist = (dx*dx + dy*dy) ** 0.5
    if dist < r:
        if dist < r * 0.55:
            return (255, 255, 255)
        return (108, 99, 255)
    return (15, 17, 23)

png = create_png(512, 512, draw)
with open('/Users/mb/Documents/TOOLS/REPO_GITS/iconify/TAURI2_APP/src-tauri/app-icon.png', 'wb') as f:
    f.write(png)
print('icon PNG created, size:', len(png), 'bytes')
