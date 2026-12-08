with open("docs/IMAGE_ACQUISITION_METHOD.md", "r", encoding="utf-8") as f:
    c = f.read()

rule_p3 = """
## 0. 核心网络与取图能力原则（P3 铁律）
- **优先通道：** 首选平台提供的 `image_search` 与宿主 `fetch_page` 工具。该通道走平台托管代理协议，不受沙箱内部 TLS 阻断限制，可高并发直接拉取外部 CDN 高清实图；
- **禁止轻率断言：** 沙箱环境内直接运行 Python/Node/curl 直连外部网络会受到沙箱网络网关阻断（`SSL_ERROR_SYSCALL`），这是正常隔离现象，**绝对不得仅凭 curl/fetch 失败就断言“不能联网”**。
"""

if "P3 铁律" not in c:
    c = rule_p3 + "\n" + c
    with open("docs/IMAGE_ACQUISITION_METHOD.md", "w", encoding="utf-8") as f:
        f.write(c)

print("Updated docs/IMAGE_ACQUISITION_METHOD.md with P3 rules.")
