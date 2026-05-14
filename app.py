import os
import pandas as pd
import torch
from transformers import BertTokenizer, BertModel
import xgboost as xgb
from flask import Flask, request, jsonify, render_template

app = Flask(__name__)

# Modelleri global olarak tanımlayalım ki her istekte baştan yüklenmesin
tokenizer = None
bert_model = None
xgb_model = None

def load_models():
    global tokenizer, bert_model, xgb_model
    
    print("BERT modeli yükleniyor...")
    tokenizer = BertTokenizer.from_pretrained('bert-base-uncased')
    bert_model = BertModel.from_pretrained('bert-base-uncased')
    
    xgb_model_path = 'xgb_model.json'
    
    # Eğer model daha önce eğitilip kaydedilmişse, doğrudan yükle
    if os.path.exists(xgb_model_path):
        print("Eğitilmiş XGBoost modeli bulundu, yükleniyor...")
        xgb_model = xgb.XGBClassifier()
        xgb_model.load_model(xgb_model_path)
    else:
        print("UYARI: Eğitilmiş model bulunamadı! Lütfen önce 'python model_egit.py' komutunu çalıştırın.")
        xgb_model = None

# Uygulama başlarken modelleri yükle
load_models()

@app.route('/')
def home():
    # Arayüzü (HTML dosyasını) kullanıcıya göster
    return render_template('index.html')

@app.route('/analiz', methods=['POST'])
def analiz_et():
    # Kullanıcıdan gelen metni al
    data = request.json
    metin = data.get('text', '')
    
    if not metin.strip():
        return jsonify({'error': 'Lütfen bir metin girin!'}), 400
        
    if xgb_model is None:
        return jsonify({'error': 'Model henüz eğitilmemiş! Lütfen terminalde "python model_egit.py" komutunu çalıştırarak modeli eğitin.'}), 400
        
    # 1. Metni BERT ile vektöre çevir
    girdiler = tokenizer([metin], padding=True, truncation=True, max_length=128, return_tensors="pt")
    with torch.no_grad():
        ciktilar = bert_model(**girdiler)
    vektor = ciktilar.last_hidden_state[:, 0, :].numpy()
    
    # 2. XGBoost ile tahmin yap
    tahmin_id = xgb_model.predict(vektor)[0]
    ihtimaller = xgb_model.predict_proba(vektor)[0]
    
    # etiketler: 0: İnsan, 1: Yapay Zeka
    sonuc_metni = "Yapay Zeka" if tahmin_id == 1 else "İnsan"
    guven_orani = float(ihtimaller[tahmin_id] * 100)
    
    return jsonify({
        'sonuc': sonuc_metni,
        'guven': round(guven_orani, 2)
    })

if __name__ == '__main__':
    # Web sunucusunu başlat
    app.run(debug=True, port=5000, use_reloader=False)
