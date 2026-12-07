# -*- coding: utf-8 -*-

with open('build.mjs', 'r', encoding='utf-8') as f:
    text = f.read()

# 检查 404 函数
start = text.find('function fourOhFour() {')
print(text[start:start+1200])

old_404_script = """    extraHead: `<meta http-equiv="refresh" content="3;url=/${urlFor(lang, 'index.html')}" />`,"""
new_404_script = """    extraHead: `<meta http-equiv="refresh" content="5;url=/${urlFor(lang, 'index.html')}" />
    <script>
      // 客户端智能 404 纠偏：若用户漏输入 .html，自动静默补全跳转
      (function() {
        var path = window.location.pathname;
        if (path && !path.endsWith('.html') && !path.endsWith('/')) {
          window.location.replace(path + '.html' + window.location.search + window.location.hash);
        }
      })();
    </script>`,
"""

assert old_404_script in text, "old_404_script not found"
text = text.replace(old_404_script, new_404_script)

with open('build.mjs', 'w', encoding='utf-8') as f:
    f.write(text)

print("Injected 404 client-side smart redirect script into build.mjs!")
