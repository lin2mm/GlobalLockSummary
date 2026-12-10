import json

with open('content/pages/zh/euro-locks-overview.md') as f:
    zh_text = f.read()

# let's find the section where 22 items are listed
idx = zh_text.find("欧洲相关条目实物图谱与可信度核对")
print(zh_text[idx:idx+3500])
