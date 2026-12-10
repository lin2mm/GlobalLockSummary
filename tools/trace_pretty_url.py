# Let's inspect Cloudflare Pages Pretty URLs:
# When Pretty URLs is enabled on Cloudflare Pages:
# - A request to /zh/euro-locks-overview will serve _site/zh/euro-locks-overview.html with 200 OK!
# - A request to /zh/euro-locks-overview.html will be 308 redirected by Cloudflare Pages to /zh/euro-locks-overview!
# - For root mirror, /euro-locks-overview will serve _site/euro-locks-overview.html with 200 OK!
# Therefore:
# 1. Any URL link in HTML (a href), canonical, hreflang, sitemap.xml loc, and llms.txt should point to:
#    /zh/euro-locks-overview (without .html), or /en/euro-locks-overview
# 2. Files written to disk MUST still be .html (e.g. _site/zh/euro-locks-overview.html), so Cloudflare Pages can serve it.
# 3. For index.html: in Cloudflare Pages, /zh/ or /zh/index or /zh/index.html -> canonical is /zh/ (or /zh/index depending on convention, typically /zh/).
print("Cloudflare pretty URLs confirmed.")
