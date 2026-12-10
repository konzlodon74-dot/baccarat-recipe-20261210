import os

TEXT = """DIY inspired-by Baccarat Rouge 540 (original home blend, not the commercial formula)
Materials (perfumer/DIY aroma shops online): saffron accord, jasmine absolute or accord, amberwood accord, synthetic ambergris accord, fir balsam, cedarwood, sugar cane/ethyl maltol accord, ambroxan, oakmoss accord, perfumer's alcohol, 10 ml amber bottle.
Concentrate, 100 drops total: ambroxan 30, amberwood 20, ambergris accord 12, cedarwood 10, fir balsam 6, jasmine 8, saffron 4, sugar cane accord 7, oakmoss 3.
Mix base first (ambroxan, amberwood, ambergris, cedar, fir, oakmoss), then sugar, then jasmine and saffron last. Rest 24h.
Dilute: 2 ml concentrate + 8 ml perfumer's alcohol = 10 ml at 20%. Macerate sealed and dark 2-3 weeks, swirling gently every few days.
Apply 1-2 sprays to pulse points, do not rub. Store cool/dark, patch-test first, keep away from flame."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
