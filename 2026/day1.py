# %%
%pip install kaleido --quiet

# %%
year = 2026; day = 1

from aocd import get_data, submit
import numpy as np
import plotly.io as pio
pio.renderers.default = "png"
data = get_data(year=year, day=day)
data = data.strip()
data = data.split("\n")


# %%
from collections import Counter
import math

x = [int(i) for i in data]
occ = [(count, val) for val, count in Counter(x).items()]
occ = sorted(occ)

x = math.prod([a[1] for a in occ[-3:]])
submit(x, part="a", day=day, year=year)

# %%
x = math.prod([a[1] for a in occ[:3]])
submit(x, part="b", day=day, year=year)
