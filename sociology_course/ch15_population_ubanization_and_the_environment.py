import pandas as pd

data = {
    "Stage_or_Era": [
        "Pre-Industrial",
        "Early Industrial",
        "Late Industrial",
        "Post-Industrial",
        "Sustainable Shift",
    ],
    "Crude_Birth_Rate_per_1000": [42.0, 36.0, 20.0, 11.0, 10.5],
    "Crude_Death_Rate_per_1000": [38.0, 18.0, 9.0, 9.5, 9.8],
    "Urban_Population_Pct": [12.0, 28.0, 58.0, 82.0, 86.0],
    "Population_Index": [1.0, 1.8, 3.4, 4.8, 5.0],
    "Affluence_Index_A": [1.0, 2.2, 5.5, 9.0, 9.5],
    "Tech_Impact_Factor_T": [1.0, 1.3, 1.1, 0.85, 0.45],
}

df = pd.DataFrame(data)
df["Natural_Increase_per_1000"] = (
    df["Crude_Birth_Rate_per_1000"] - df["Crude_Death_Rate_per_1000"]
)
df["IPAT_Impact"] = (
    df["Population_Index"] * df["Affluence_Index_A"] * df["Tech_Impact_Factor_T"]
).round(2)

print(df.to_string(index=False))