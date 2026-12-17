import os

ENTRY = """MIDNIGHT PANTRY RESCUE: CRISPY CHICKPEA TOMATO PASTA
Serves 2 · 20 min · one pan, one pot

180g dry spaghetti
240g chickpeas, drained (400g tin)
400g tinned chopped tomatoes
35g olive oil (30g + 5g to finish)
10g garlic, 2g chilli flakes, 2g smoked paprika
4g salt (split), 10g tomato paste, 5g sugar
10g lemon juice, 40g grated hard cheese (optional)

1. Boil pasta in salted water 1 min shy of packet time; save 250g pasta water.
2. Fry chickpeas in 30g oil with 2g salt + paprika, medium-high, 6-7 min, shaking rarely, until golden-crisp.
3. Lower heat; fry garlic, chilli, tomato paste 1 min until brick-red.
4. Add tomatoes, sugar, remaining salt; simmer 5 min until thick and glossy.
5. Add pasta + 120g pasta water; toss hard 1-2 min, splashing in more until it clings like silk. Off heat: lemon, last oil, cheese.
Pro tip: starchy pasta water IS the sauce — never tip it away. Acid last wakes it up; taste before extra salt.
"""

os.makedirs('/output', exist_ok=True)
with open('/output/entry.txt', 'w', encoding='utf-8') as f:
    f.write(ENTRY)
