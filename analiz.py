import pandas as pd
from scipy import stats

GEREKLI = ["Gender", "CGPA", "Depression"]

def veriyi_dogrula(df):
    eksik = [s for s in GEREKLI if s not in df.columns]
    if eksik:
        raise ValueError(f"Eksik sütun: {eksik}")
    if df.empty:
        raise ValueError("Veri seti boş")
    if not df["CGPA"].between(0, 4).all():
        raise ValueError("CGPA 0-4 aralığında olmalı")
    return df

def veriyi_yukle(yol):
    return veriyi_dogrula(pd.read_csv(yol))

def cgpa_karsilastir(df):
    kadin = df.loc[df["Gender"] == "Female", "CGPA"]
    erkek = df.loc[df["Gender"] == "Male", "CGPA"]
    return stats.mannwhitneyu(kadin, erkek)
