# -*- coding: utf-8 -*-
import json
import os

redirect_rules = [
    # Top-level short alias
    "/competitors /zh/competitors 301",
    "/competitors-timeline /zh/competitors-timeline 301",
    
    # Common old ID redirects to canonical pages
    "/zh/lock/nuki-3 /zh/competitors-nuki-3 301",
    "/en/lock/nuki-3 /en/competitors-nuki-3 301",
    "/zh/lock/nuki-4 /zh/competitors-nuki-4-pro 301",
    "/en/lock/nuki-4 /en/competitors-nuki-4-pro 301",
    "/zh/lock/tedee-go /zh/competitors-tedee-go 301",
    "/en/lock/tedee-go /en/competitors-tedee-go 301",
    "/zh/lock/tedee-pro /zh/competitors-tedee-pro 301",
    "/en/lock/tedee-pro /en/competitors-tedee-pro 301",
    "/zh/lock/danalock-v3 /zh/competitors-danalock-v3 301",
    "/en/lock/danalock-v3 /en/competitors-danalock-v3 301",
    "/zh/lock/yale-linus-l2 /zh/competitors-yale-linus-l2 301",
    "/en/lock/yale-linus-l2 /en/competitors-yale-linus-l2 301",
    
    # Extension fallbacks
    "/zh/competitors.html /zh/competitors 301",
    "/en/competitors.html /en/competitors 301",
    "/zh/competitors-timeline.html /zh/competitors-timeline 301",
    "/en/competitors-timeline.html /en/competitors-timeline 301",
]

content = "\n".join(redirect_rules) + "\n"

# Write to public/_redirects so build.mjs copies it to _site/_redirects automatically
os.makedirs("public", exist_ok=True)
with open("public/_redirects", "w", encoding="utf-8") as f:
    f.write(content)

print("Generated public/_redirects with 301 server-side redirect rules!")
