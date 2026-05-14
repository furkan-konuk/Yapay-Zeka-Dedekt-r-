import os
import pandas as pd
import torch
from transformers import BertTokenizer, BertModel
import xgboost as xgb

def train_and_save_model():
    print("--- 1. Aşama: Veri Yükleniyor ---")
    if not os.path.exists('veri.csv'):
        print("HATA: 'veri.csv' dosyası bulunamadı! Lütfen bu dosyanın kodla aynı klasörde olduğundan emin olun.")
        return

    df = pd.read_csv('veri.csv')
    df = df.dropna()
    df = df.sample(frac=1, random_state=42).reset_index(drop=True)
    
    X_metinler = df['text'].tolist()
    y_etiketler = df['label'].tolist()
    
    # Hızlı eğitim için ilk 500 satır
    X_kucuk = X_metinler[:500]
    y_kucuk = y_etiketler[:500]
    
    print("\n--- 2. Aşama: BERT Modeli Yükleniyor ---")
    tokenizer = BertTokenizer.from_pretrained('bert-base-uncased')
    bert_model = BertModel.from_pretrained('bert-base-uncased')
    
    def vektorlestir(metin_listesi):
        girdiler = tokenizer(metin_listesi, padding=True, truncation=True, max_length=128, return_tensors="pt")
        with torch.no_grad():
            ciktilar = bert_model(**girdiler)
        vektorler = ciktilar.last_hidden_state[:, 0, :] 
        return vektorler.numpy()
        
    print("\n--- 3. Aşama: Metinler Vektöre Çevriliyor (Bilgisayar hızına göre 1-3 dakika sürebilir) ---")
    X_vektorler = vektorlestir(X_kucuk)
    
    print("\n--- 4. Aşama: XGBoost Modeli Eğitiliyor ---")
    xgb_model = xgb.XGBClassifier(eval_metric='logloss')
    xgb_model.fit(X_vektorler, y_kucuk)
    
    print("\n--- 5. Aşama: Model Kaydediliyor ---")
    xgb_model.save_model('xgb_model.json')
    print("\nBAŞARILI: Model 'xgb_model.json' olarak kaydedildi.")
    print("Artık 'python app.py' komutunu çalıştırarak web arayüzünü başlatabilirsiniz!")

if __name__ == "__main__":
    train_and_save_model()
