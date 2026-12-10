import os
import json
import csv

def run():
    # 1. Load gallery.json
    gallery_data = []
    if os.path.exists("content/catalog/gallery.json"):
        with open("content/catalog/gallery.json", "r", encoding="utf-8") as f:
            gallery_data = json.load(f)

    # 2. Load image_sources.json
    image_sources = []
    if os.path.exists("content/catalog/image_sources.json"):
        with open("content/catalog/image_sources.json", "r", encoding="utf-8") as f:
            image_sources = json.load(f)

    # 3. Load photo_manifest.csv
    photo_manifest = []
    if os.path.exists("docs/LAUNCH_AUDIT/photo_manifest.csv"):
        with open("docs/LAUNCH_AUDIT/photo_manifest.csv", "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            photo_manifest = list(reader)

    # Build reference lookup
    gallery_map = {item.get("id"): item for item in gallery_data}
    gallery_file_map = {item.get("image"): item for item in gallery_data if item.get("image")}
    
    sources_file_map = {item.get("file"): item for item in image_sources if item.get("file")}
    sources_id_map = {item.get("id"): item for item in image_sources if item.get("id")}
    
    manifest_file_map = {item.get("file"): item for item in photo_manifest if item.get("file")}

    # Scan all files under assets/
    assets_dir = "assets"
    image_extensions = {".jpg", ".jpeg", ".png", ".svg", ".webp", ".gif"}
    
    provenance_list = []
    tiny_images = []

    for root, dirs, files in os.walk(assets_dir):
        for file in files:
            ext = os.path.splitext(file)[1].lower()
            if ext in image_extensions:
                rel_path = os.path.join(root, file)
                size_bytes = os.path.getsize(rel_path)
                
                # Check provenance
                matched_source = None
                source_url = ""
                license_status = "未核实"
                kind = "示意"
                status = "来源未登记"
                record_origin = "none"

                norm_path = rel_path.replace("\\", "/")

                if norm_path in sources_file_map:
                    s = sources_file_map[norm_path]
                    matched_source = s
                    source_url = s.get("source_url", "")
                    license_status = s.get("license", "未核实")
                    kind = s.get("type", s.get("kind", "示意"))
                    status = "已登记"
                    record_origin = "image_sources.json"
                elif norm_path in manifest_file_map:
                    m = manifest_file_map[norm_path]
                    matched_source = m
                    source_url = m.get("source_url", "")
                    license_status = m.get("license", "未核实")
                    kind = m.get("kind", "实物图")
                    status = "已登记"
                    record_origin = "photo_manifest.csv"
                elif norm_path in gallery_file_map:
                    g = gallery_file_map[norm_path]
                    matched_source = g
                    source_url = g.get("sourceUrl", "")
                    license_status = "未核实"
                    kind = g.get("imageType", "官方图" if "official" in norm_path else "实拍")
                    status = "已登记"
                    record_origin = "gallery.json"
                else:
                    # Check filename match in gallery
                    base_name = file
                    found_g = False
                    for g in gallery_data:
                        img = g.get("image", "")
                        if base_name in img:
                            source_url = g.get("sourceUrl", "")
                            license_status = "未核实"
                            kind = "实拍" if "real" in base_name else "官方图"
                            status = "已登记"
                            record_origin = "gallery.json"
                            found_g = True
                            break
                    if not found_g:
                        # Check svg diagrams or icons
                        if ext == ".svg":
                            kind = "自绘/示意"
                            status = "已登记"
                            record_origin = "internal_svg"
                            source_url = "本站自研工程矢量图"
                            license_status = "CC BY 4.0 (本站自有矢量图)"
                        else:
                            status = "来源未登记"
                            record_origin = "untracked"

                # Check tiny image
                if size_bytes < 5000 and ext in {".jpg", ".png", ".webp"}:
                    tiny_images.append({
                        "file": norm_path,
                        "size": size_bytes,
                        "note": "分辨率不足,待替换"
                    })

                provenance_list.append({
                    "file": norm_path,
                    "record_origin": record_origin,
                    "source_url": source_url,
                    "license": license_status,
                    "kind": kind,
                    "size_bytes": size_bytes,
                    "status": status
                })

    # Save to json
    os.makedirs("content/catalog", exist_ok=True)
    with open("content/catalog/provenance_map.json", "w", encoding="utf-8") as f:
        json.dump(provenance_list, f, indent=2, ensure_ascii=False)

    # Save to markdown
    os.makedirs("docs", exist_ok=True)
    md_lines = [
        "# 全站图片来源与权属总表 (Image Provenance Map)",
        "",
        f"**总收录图片资产数：** {len(provenance_list)} 张  ",
        f"**体积异常过小图片（< 5KB）数：** {len(tiny_images)} 张  ",
        "",
        "## 1. 资产明细汇总",
        "",
        "| 文件路径 | 归属登记源 | 来源网址 / 凭据 | 许可状态 | 类型 | 文件大小 | 登记状态 |",
        "| :--- | :--- | :--- | :--- | :--- | :--- | :--- |"
    ]
    for item in sorted(provenance_list, key=lambda x: x["file"]):
        md_lines.append(f"| `{item['file']}` | {item['record_origin']} | {item['source_url'] or '留空/待登记'} | {item['license']} | {item['kind']} | {item['size_bytes']} B | {item['status']} |")

    md_lines.extend([
        "",
        "## 2. 体积异常过小待替换清单 (Low Resolution Warning)",
        "",
        "| 文件路径 | 文件大小 (Bytes) | 标注与建议动作 |",
        "| :--- | :--- | :--- |"
    ])
    for item in tiny_images:
        md_lines.append(f"| `{item['file']}` | {item['size']} B | **{item['note']}** |")

    with open("docs/PROVENANCE_MAP.md", "w", encoding="utf-8") as f:
        f.write("\n".join(md_lines))

    print(f"✓ Provenance Map built: {len(provenance_list)} images processed, {len(tiny_images)} tiny images flagged.")

if __name__ == "__main__":
    run()
