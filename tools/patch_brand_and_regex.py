with open("build.mjs", "r", encoding="utf-8") as f:
    code = f.read()

# Let us check applyLinkTargets in build.mjs
# When matching <a\b([^>]*?)>([\s\S]*?)<\/a>, if an <a> contains SVG or complex tags, it may match differently.
# But even better: let us handle <a> tag by appending aria-label IF aria-label does NOT overwrite text, OR append visually-hidden span.
# In C1 requirement:
# "链接的新标签页提示不得覆盖可见文字：删除 aria-label="在新标签页打开" 这种整体覆盖；改为在链接内追加视觉隐藏的"（在新标签页打开）"文本，或用 aria-label="可见文字（在新标签页打开）"，保证可访问名称包含可见文字。"
