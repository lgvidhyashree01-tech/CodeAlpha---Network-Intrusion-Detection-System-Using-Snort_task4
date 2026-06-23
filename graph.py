import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Attack":["ICMP","Port Scan"],
    "Count":[15,5]
}

df = pd.DataFrame(data)

plt.bar(df["Attack"],df["Count"])
plt.title("Detected Attacks")
plt.xlabel("Attack Type")
plt.ylabel("Count")
plt.show()