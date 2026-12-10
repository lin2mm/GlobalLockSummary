with open('build.mjs', 'r', encoding='utf-8') as f:
    c = f.read()

# Update dynamic counters logic to match new labels
c = c.replace("item.label = `锁型总览 (${lockTotal})`", "item.label = `锁型图库 (${lockTotal})`")
c = c.replace("item.label = `Lock Catalog (${lockTotal})`", "item.label = `Lock Catalog (${lockTotal})`")
c = c.replace("item.label = `避坑实录 (${caseTotal})`", "item.label = `现场实录 (${caseTotal})`")
c = c.replace("item.label = `Field Pitfalls (${caseTotal})`", "item.label = `Field Records (${caseTotal})`")
c = c.replace("item.label = `转接工具 (${adapterTotal})`", "item.label = `转接工具 (${adapterTotal})`")
c = c.replace("item.label = `Adapters & BOM (${adapterTotal})`", "item.label = `Adapters (${adapterTotal})`")

with open('build.mjs', 'w', encoding='utf-8') as f:
    f.write(c)

print("Updated build.mjs dynamic navigation rewrite labels!")
