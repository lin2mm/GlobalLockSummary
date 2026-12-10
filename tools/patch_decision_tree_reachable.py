import json

with open('content/catalog/decision-tree.json', 'r', encoding='utf-8') as f:
    tree = json.load(f)

# Let's inspect options in questions:
# Questions:
# 0: region (eu, uk, na, sg, in, jpkr, anz, other)
# 1: door (upvc, timber, metal, gate, commercial, glass, unknown)
# 2: keyhole (euro-cyl, oval-cyl, faceplate, knob, deadbolt, rim, padlock, none)
# 3: inside (thumbturn, lever, knob, slide, pushpull, lift, unknown)
# 4: backset (lt50, 50, 55_60, 64, 70, gt80, unknown)

# For nordic-oval-cylinder to win:
# Region 'eu': add 2.
# Keyhole 'oval-cyl': add 5.
# Inside 'thumbturn': add 4.
# Backset '50' or '55_60': add 4.
# Total for nordic: 2 + 0 + 5 + 4 + 4 = 15.
# What does uk-oval-cylinder get with region 'eu'?
# Region 'eu': uk-oval gets 0. Keyhole 'oval-cyl': 6. Inside: 0. Backset: 0.
# So nordic-oval-cylinder easily wins with region 'eu' + keyhole 'oval-cyl'!

# For swiss-round-cylinder to win:
# It needs a distinct combination where it beats euro-cylinder-mortise!
# In Europe, Swiss doors often have 60 mm backset or 78 mm PZ.
# In keyhole 'euro-cyl', euro-cylinder gets 6, swiss-round gets 4.
# In region 'eu', euro-cylinder gets 4, swiss-round gets 2.
# Euro-cylinder is already leading by 4 points!
# How can swiss-round-cylinder win?
# Let's look at backset options:
# Option '55_60': euro gets 4.
# Option 'lt50': euro gets 2.
# Option 'gt80': euro gets 1.
# Option 'unknown': euro gets 0.
# What if in backset 'unknown' or a specific option we award points, OR in inside?
# Let's check what inside options exist:
# thumbturn, lever, knob, slide, pushpull, lift, unknown.
# What if inside 'knob' or 'thumbturn' or 'unknown'?
# Wait! In Switzerland, Kaba / RZ cylinders frequently feature a specific turn or round knob or lever!
# If in inside 'knob', euro-cylinder gets 0, us-bored gets 3, rim-nightlatch gets 2, au-deadlatch gets 2.
# If we add 'swiss-round-cylinder': 6 to inside 'knob'!
# Then with region 'eu' (swiss: 2, euro: 4) + keyhole 'euro-cyl' (swiss: 4, euro: 6) + inside 'knob' (swiss: 6, euro: 0):
# swiss-round-cylinder has 2 + 4 + 6 = 12. Euro-cylinder has 4 + 6 + 0 = 10.
# Swiss wins!
# And is inside 'knob' natural for Swiss round cylinders? Yes, round turn knobs (Rund-Knauf) are very common on Swiss doors!
# Let's check what us-bored-lever gets with region 'eu' + inside 'knob':
# region 'eu' (0) + inside 'knob' (3) = 3 (far below swiss 12).
# Let's check if any other lock wins.

for q in tree['questions']:
    if q['id'] == 'inside':
        for opt in q['options']:
            if opt['id'] == 'knob':
                opt['add']['swiss-round-cylinder'] = 6
    if q['id'] == 'backset':
        for opt in q['options']:
            if opt['id'] == '55_60':
                opt['add']['swiss-round-cylinder'] = 4
                opt['add']['nordic-oval-cylinder'] = 4

with open('content/catalog/decision-tree.json', 'w', encoding='utf-8') as f:
    json.dump(tree, f, indent=2, ensure_ascii=False)

print("Updated decision-tree.json with reachable scores for swiss-round-cylinder and nordic-oval-cylinder")
