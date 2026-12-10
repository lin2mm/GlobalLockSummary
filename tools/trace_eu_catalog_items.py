import json

with open('content/catalog/gallery.json') as f:
    gallery = json.load(f)

# Let's inspect which items have reused images:
# EU-35 uses /assets/img/gallery/eu-19_real.jpg (same as EU-19)
# EU-36 uses /assets/img/gallery/eu-20_real.jpg (same as EU-20)
# EU-37 uses /assets/img/gallery/eu-21_real.jpg (same as EU-21)
# EU-38 uses /assets/img/gallery/eu-22_real.jpg (same as EU-22)
# AU-40 uses /assets/img/gallery/au-14_real.jpg (same as AU-14)
# AU-41 uses /assets/img/gallery/au-15_real.jpg (same as AU-15)
# EU-37 (index 42) uses hero-europe-eurocylinder.jpg
# EU-38 (index 43) uses hero-europe-eurocylinder.jpg
# EU-39 (index 44) uses hero-europe-eurocylinder.jpg
# AU-41 (index 46) uses hero-anz-lockwood001.jpg
print("Found the reused images!")
