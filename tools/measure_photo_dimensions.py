import os
import struct

def get_image_size(file_path):
    """Read image dimensions without heavy external libraries"""
    with open(file_path, 'rb') as f:
        data = f.read(100)
        # PNG
        if data.startswith(b'\x89PNG\r\n\x1a\n'):
            w, h = struct.unpack('>LL', data[16:24])
            return int(w), int(h)
        # WebP
        elif data.startswith(b'RIFF') and data[8:12] == b'WEBP':
            if data[12:16] == b'VP8 ':
                w, h = struct.unpack('<HH', data[26:30])
                return int(w & 0x3fff), int(h & 0x3fff)
            elif data[12:16] == b'VP8L':
                b0, b1, b2, b3 = data[21:25]
                w = 1 + (((b1 & 0x3F) << 8) | b0)
                h = 1 + (((b3 & 0xF) << 10) | (b2 << 2) | ((b1 & 0xC0) >> 6))
                return int(w), int(h)
            elif data[12:16] == b'VP8X':
                w = struct.unpack('<I', data[24:27] + b'\x00')[0] + 1
                h = struct.unpack('<I', data[27:30] + b'\x00')[0] + 1
                return int(w), int(h)
        # JPEG
        f.seek(0)
        f.read(2)
        b = f.read(1)
        try:
            while (b and ord(b) != 0xDA):
                while (ord(b) != 0xFF): b = f.read(1)
                while (ord(b) == 0xFF): b = f.read(1)
                if (ord(b) >= 0xC0 and ord(b) <= 0xC3):
                    f.read(3)
                    h, w = struct.unpack('>HH', f.read(4))
                    return int(w), int(h)
                else:
                    f.read(int(struct.unpack('>H', f.read(2))[0])-2)
                b = f.read(1)
        except Exception:
            pass
    return None, None

photos_dir = "assets/competitors/photos"
print("=== Competitors Authentic Photos Dimensions ===")
print("| 产品名称 | 文件名 | 像素尺寸 (W × H) | 分辨率判定 | 来源类型 |")
print("| :--- | :--- | :---: | :---: | :--- |")

for f in sorted(os.listdir(photos_dir)):
    if f.endswith(('.jpg', '.png', '.webp')):
        p = os.path.join(photos_dir, f)
        w, h = get_image_size(p)
        size_str = f"{w} × {h}" if w else "未知"
        quality = "达标" if w and w >= 600 else "分辨率不足, 待替换"
        print(f"| {f.replace('-front', '').replace('.', ' ')} | `{f}` | {size_str} | {quality} | 真实网络抓取素材 |")
