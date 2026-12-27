# Öğrenci Depresyon Veri Setinin İstatistiksel Analizi ve Yazılım Testleri

Gökdeniz Çetin, Marmara Üniversitesi. Araştırma Yöntem ve Teknikleri final projesi.

4464 öğrencilik açık veri seti betimsel istatistik, Mann-Whitney U, Spearman korelasyonu ve ki-kare ile incelenmiştir. Depresyon göstergesi klinik tanı değildir.

## Dosyalar
- `depresyon(3).ipynb`: analizler (Google Colab)
- `analiz.py`: veri yükleme, doğrulama, CGPA karşılaştırması
- `main.py`: komut satırından çalıştırma
- `tests/`: birim, entegrasyon, sistem, kara kutu ve beyaz kutu testleri
- `outputs/`: grafikler, UML diyagramları, test çıktısı

## Kurulum ve çalıştırma
    git clone https://github.com/gcetin74/Depresyon_arastirma_yontem.git
    cd Depresyon_arastirma_yontem
    pip install -r requirements.txt
    python main.py
    python -m pytest -v --cov=analiz --cov-branch

Beklenen: `n=4464, U=2462119, p=0.956` ve `9 passed`.

Defter için `Student_Depression_Dataset.csv` dosyası Colab'da `/content` klasörüne yüklenmelidir.

## Veri seti
Haque, O. ve Alom, S. (2026), Student Depression Detection Dataset, Mendeley Data, V2, https://doi.org/10.17632/xn9cb5zpgg.2, CC BY 4.0.

## Yapay zekâ kullanımı
Anthropic Claude'dan analiz planı, ek analiz ve test kodları, `analiz.py`, `main.py`, UML diyagramları, metin taslakları ve belgelendirme konusunda yardım alınmıştır.
