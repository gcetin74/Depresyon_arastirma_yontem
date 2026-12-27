import subprocess, sys
import pandas as pd
import pytest
from analiz import veriyi_yukle, veriyi_dogrula, cgpa_karsilastir

def ornek(cgpa=3.0):
    return pd.DataFrame({"Gender": ["Female", "Male"], "CGPA": [cgpa, 3.0],
                         "Depression": ["Yes", "No"]})

# 1) Birim testi
def test_birim_ayni_gruplar():
    assert cgpa_karsilastir(ornek()).statistic == 0.5

# 2) Entegrasyon testi
def test_entegrasyon_yukle_ve_karsilastir():
    sonuc = cgpa_karsilastir(veriyi_yukle("Student_Depression_Dataset.csv"))
    assert sonuc.pvalue == pytest.approx(0.956, abs=0.001)

# 3) Sistem testi
def test_sistem_bastan_sona():
    r = subprocess.run([sys.executable, "main.py"], capture_output=True, text=True)
    assert r.returncode == 0
    assert "p=0.956" in r.stdout

# 4) Kara kutu: sınır değer analizi
@pytest.mark.parametrize("deger", [0.0, 4.0])
def test_kara_kutu_gecerli_sinir(deger):
    veriyi_dogrula(ornek(deger))

@pytest.mark.parametrize("deger", [-0.01, 4.01])
def test_kara_kutu_gecersiz_sinir(deger):
    with pytest.raises(ValueError):
        veriyi_dogrula(ornek(deger))

# 5) Beyaz kutu: kalan dallar
def test_beyaz_kutu_eksik_sutun():
    with pytest.raises(ValueError, match="Eksik"):
        veriyi_dogrula(ornek().drop(columns="CGPA"))

def test_beyaz_kutu_bos_veri():
    with pytest.raises(ValueError, match="boş"):
        veriyi_dogrula(ornek().iloc[0:0])
