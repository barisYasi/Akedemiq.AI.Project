<<<<<<< HEAD
# Akedemiq.AI.Project
=======
# 🔐 FaceSecure - Yüz Tanıma Kimlik Doğrulama Sistemi

![Python](https://img.shields.io/badge/python-v3.9+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![Status](https://img.shields.io/badge/status-development-orange.svg)

## 📋 Proje Hakkında

FaceSecure, yüz tanıma teknolojisi kullanarak kimlik doğrulama yapan güvenli bir sistemdir. OpenCV, MediaPipe ve TensorFlow teknolojileri ile geliştirilmiştir.

## ✨ Özellikler

- **🎯 Yüz Kayıt Sistemi**: 10+ farklı pozda yüz verisi toplama
- **👁️ Canlı Yüz Algılama**: Gerçek zamanlı kamera ile yüz tespiti  
- **🔒 Güvenli Kimlik Doğrulama**: 128-boyutlu embedding ile benzerlik hesaplama
- **📊 Admin Paneli**: Kullanıcı yönetimi ve sistem izleme
- **📝 Detaylı Loglama**: Başarısız girişlerin timestamp + IP ile kaydı

## 🛠️ Teknolojiler

- **Backend**: Python, Flask, MongoDB
- **Computer Vision**: OpenCV, MediaPipe, TensorFlow
- **Frontend**: Streamlit
- **Authentication**: JWT Token
- **Deployment**: Docker, Docker Compose

## 🚀 Hızlı Başlangıç

### Kurulum

1. **Virtual environment oluşturun**
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# venv\Scripts\activate  # Windows
```

2. **Dependencies yükleyin**
```bash
pip install -r requirements.txt
```

3. **Environment dosyasını konfigüre edin**
```bash
cp .env.example .env
# .env dosyasını düzenleyin
```

4. **Uygulamayı çalıştırın**
```bash
python run.py
```

## 🏗️ Proje Yapısı

```
FaceSecure/
├── app/                 # Backend uygulaması
│   ├── config/         # Konfigürasyon dosyaları
│   ├── models/         # Database modelleri
│   ├── services/       # İş mantığı servisleri
│   ├── api/            # API route'ları
│   └── utils/          # Yardımcı fonksiyonlar
├── frontend/           # Streamlit arayüzü
├── tests/              # Test dosyaları
├── docker/             # Docker konfigürasyonları
├── models/             # AI modelleri
└── data/               # Veri depolama
```

## 🚧 Geliştirme Durumu

- [x] ✅ Temel proje yapısı
- [ ] 🔄 Face detection modülü
- [ ] 🔄 Embedding sistemi  
- [ ] 🔄 MongoDB integration
- [ ] 🔄 API endpoints
- [ ] 🔄 Streamlit frontend
- [ ] 🔄 Docker containerization

## 📄 Lisans

Bu proje MIT lisansı altında lisanslanmıştır.

---

⚠️ **Not**: Bu sistem geliştirme aşamasındadır. İlk kurulumda sadece temel Flask uygulaması çalışacaktır.
>>>>>>> e113830 (İlk tam proje yüklemesi)
