# Yapay Zeka Metin Dedektörü (AI Text Detector)

Bu proje, bir metnin insan tarafından mı yoksa yapay zeka (LLM) tarafından mı yazıldığını tespit etmek için geliştirilmiş makine öğrenmesi tabanlı bir uygulamadır.

## Özellikler
- **Doğal Dil İşleme:** BERT (bert-base-uncased) modeli ile metinlerden vektörel öznitelik çıkarımı.
- **Sınıflandırma:** XGBoost algoritması ile yüksek doğrulukta tahmin yapma.
- **Web Arayüzü:** Flask tabanlı modern, kullanımı kolay ve şık bir web kullanıcı arayüzü.

## Kurulum (Nasıl Çalıştırılır?)

Bu projeyi bilgisayarınızda çalıştırmak için aşağıdaki adımları sırayla izleyin:

### 1. Gereksinimlerin Kurulması
Bilgisayarınızda Python yüklü olmalıdır. Ardından terminali (veya komut satırını) açıp projenin bulunduğu klasöre gidin ve şu komutu çalıştırın:
```bash
pip install -r requirements.txt
```

### 2. Modelin Eğitilmesi
Modelin tahmin yapabilmesi için öncelikle elinizdeki verilerle (`veri.csv`) eğitilmesi gerekmektedir. Eğitim işlemini başlatmak için:
```bash
python model_egit.py
```
Bu işlem bilgisayarınızın hızına bağlı olarak 1-3 dakika sürebilir. İşlem bittiğinde `xgb_model.json` adında bir dosya oluşacaktır.

### 3. Web Arayüzünün Başlatılması
Model eğitildikten sonra, web arayüzünü başlatmak için şu komutu girin:
```bash
python app.py
```

### 4. Arayüzün Kullanılması
Terminalde `Running on http://127.0.0.1:5000` yazısını gördüğünüzde, internet tarayıcınızı açın ve adres çubuğuna şu bağlantıyı yapıştırın:
**http://localhost:5000**

Açılan şık ekrana istediğiniz İngilizce bir metni yapıştırarak test edebilirsiniz.

## Proje Klasör Yapısı
* `model_egit.py` : Veri setini kullanarak XGBoost modelini eğiten kod dosyası.
* `app.py` : Web sitesini yayınlayan Flask sunucu dosyası.
* `templates/` ve `static/` : Web sitesinin tasarımı ve görünümü ile ilgili HTML, CSS ve JavaScript dosyaları.
* `verimaden/` : Daha gelişmiş model mimarileri ve çapraz doğrulamalar (Cross Validation) barındıran profesyonel test klasörü.
