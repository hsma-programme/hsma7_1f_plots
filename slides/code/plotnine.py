import pandas as pd
from plotnine import aes, geom_line, ggplot

data = pd.DataFrame()
data["time"] = [11, 12, 23, 31, 46, 52, 61, 72, 83]
data["count"] = [23, 61, 65, 81, 60, 15, 29, 40, 42]


(ggplot(data, aes("time", "count")) + geom_line())
