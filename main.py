from analiz import veriyi_yukle, cgpa_karsilastir

df = veriyi_yukle("Student_Depression_Dataset.csv")
s = cgpa_karsilastir(df)
print(f"n={len(df)}, U={s.statistic:.0f}, p={s.pvalue:.3f}")
