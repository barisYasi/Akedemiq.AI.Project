"""
FaceSecure Streamlit Frontend
Ana arayüz uygulaması
"""

import streamlit as st
import cv2
import numpy as np
import requests
import base64
import json
from PIL import Image
import io

# Sayfa konfigürasyonu
st.set_page_config(
    page_title="FaceSecure - Yüz Tanıma Sistemi",
    page_icon="🔐",
    layout="wide",
    initial_sidebar_state="expanded"
)

# API Base URL
API_BASE_URL = "http://localhost:8000/api"

def main():
    """Ana uygulama"""
    
    # Header
    st.title("🔐 FaceSecure")
    st.markdown("**Yüz Tanıma Tabanlı Kimlik Doğrulama Sistemi**")
    
    # Sidebar
    with st.sidebar:
        st.header("⚙️ Ayarlar")
        
        # API Status kontrolü
        api_status = check_api_status()
        if api_status:
            st.success("✅ API Bağlantısı Aktif")
        else:
            st.error("❌ API Bağlantısı Yok")
            st.stop()
        
        # Mode seçimi
        mode = st.selectbox(
            "İşlem Modu",
            ["Yüz Algılama", "Kamera Test", "API Test"]
        )
    
    # Ana içerik
    if mode == "Yüz Algılama":
        face_detection_page()
    elif mode == "Kamera Test":
        camera_test_page()
    elif mode == "API Test":
        api_test_page()

def check_api_status():
    """API durumu kontrolü"""
    try:
        response = requests.get(f"http://localhost:8000/api/health", timeout=3)
        return response.status_code == 200
    except:
        return False

def face_detection_page():
    """Yüz algılama sayfası"""
    
    st.header("👁️ Yüz Algılama")
    
    # Upload seçenekleri
    upload_method = st.radio(
        "Görüntü Kaynağı",
        ["Dosya Yükleme", "Kameradan Çekme", "URL'den Yükleme"]
    )
    
    image = None
    
    if upload_method == "Dosya Yükleme":
        uploaded_file = st.file_uploader(
            "Görüntü dosyası seçin",
            type=['jpg', 'jpeg', 'png', 'bmp'],
            help="JPG, PNG, BMP formatlarında görüntü yükleyebilirsiniz"
        )
        
        if uploaded_file:
            image = Image.open(uploaded_file)
            st.image(image, caption="Yüklenen Görüntü", use_column_width=True)
    
    elif upload_method == "Kameradan Çekme":
        st.info("📸 Kamera özelliği bir sonraki güncellemede eklenecek")
        
    elif upload_method == "URL'den Yükleme":
        image_url = st.text_input("Görüntü URL'si")
        if image_url:
            try:
                response = requests.get(image_url)
                image = Image.open(io.BytesIO(response.content))
                st.image(image, caption="URL'den Yüklenen Görüntü", use_column_width=True)
            except Exception as e:
                st.error(f"Görüntü yüklenemedi: {e}")
    
    # Analiz ayarları
    st.subheader("🔧 Analiz Ayarları")
    
    col1, col2 = st.columns(2)
    
    with col1:
        draw_landmarks = st.checkbox("Yüz işaretlerini çiz", value=True)
        show_quality_score = st.checkbox("Kalite skorunu göster", value=True)
    
    with col2:
        confidence_threshold = st.slider(
            "Güven Eşiği",
            min_value=0.1,
            max_value=1.0,
            value=0.5,
            step=0.1
        )
    
    # Analiz butonu
    if st.button("🎯 Yüz Analizi Yap", type="primary") and image:
        
        with st.spinner("Yüz algılama yapılıyor..."):
            try:
                # Image'i base64'e dönüştür
                img_buffer = io.BytesIO()
                image.save(img_buffer, format='JPEG')
                img_base64 = base64.b64encode(img_buffer.getvalue()).decode()
                
                # API request
                response = requests.post(
                    f"{API_BASE_URL}/face_detection/detect",
                    json={
                        'image': img_base64,
                        'draw_landmarks': draw_landmarks
                    },
                    timeout=10
                )
                
                if response.status_code == 200:
                    result = response.json()
                    
                    # Sonuçları göster
                    st.success(f"✅ Analiz tamamlandı! {result['count']} yüz bulundu")
                    
                    # Sonuçları iki sütunda göster
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        st.subheader("📊 Algılanan Yüzler")
                        
                        for i, face in enumerate(result['faces']):
                            with st.expander(f"Yüz {i+1}"):
                                
                                st.write(f"**Güven Skoru:** {face['confidence']:.3f}")
                                st.write(f"**Alan:** {face['area']} pixel")
                                st.write(f"**Konum:** ({face['bbox']['x']}, {face['bbox']['y']})")
                                
                                if show_quality_score and 'quality' in face:
                                    quality = face['quality']
                                    st.write(f"**Kalite Skoru:** {quality['quality_score']:.1f}/100")
                                    
                                    if quality['is_good_quality']:
                                        st.success("✅ İyi kalite")
                                    else:
                                        st.warning("⚠️ Düşük kalite")
                                        
                                    if quality['issues']:
                                        st.write("**Sorunlar:**")
                                        for issue in quality['issues']:
                                            st.write(f"- {issue}")
                    
                    with col2:
                        if 'annotated_image' in result:
                            st.subheader("🎯 İşaretli Görüntü")
                            
                            # Base64'ten image'e dönüştür
                            annotated_data = base64.b64decode(result['annotated_image'])
                            annotated_image = Image.open(io.BytesIO(annotated_data))
                            
                            st.image(
                                annotated_image,
                                caption="Algılanan yüzlerle işaretli görüntü",
                                use_column_width=True
                            )
                
                else:
                    st.error(f"API Hatası: {response.status_code}")
                    if response.text:
                        st.error(response.text)
                        
            except Exception as e:
                st.error(f"Hata oluştu: {e}")

def camera_test_page():
    """Kamera test sayfası"""
    
    st.header("📹 Kamera Test")
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("🟢 Kamerayı Başlat"):
            try:
                response = requests.post(f"{API_BASE_URL}/face_detection/camera/start")
                if response.status_code == 200:
                    st.success("✅ Kamera başlatıldı")
                else:
                    st.error("❌ Kamera başlatılamadı")
            except Exception as e:
                st.error(f"Hata: {e}")
    
    with col2:
        if st.button("🔴 Kamerayı Durdur"):
            try:
                response = requests.post(f"{API_BASE_URL}/face_detection/camera/stop")
                if response.status_code == 200:
                    st.success("✅ Kamera durduruldu")
                else:
                    st.error("❌ Kamera durdurulamadı")
            except Exception as e:
                st.error(f"Hata: {e}")
    
    # Kamera bilgileri
    if st.button("📊 Kamera Bilgileri"):
        try:
            response = requests.get(f"{API_BASE_URL}/face_detection/camera/info")
            if response.status_code == 200:
                info = response.json()
                st.json(info)
        except Exception as e:
            st.error(f"Hata: {e}")

def api_test_page():
    """API test sayfası"""
    
    st.header("🔌 API Test")
    
    # Mevcut endpoint'leri göster
    endpoints = [
        {"name": "Health Check", "url": "/api/health", "method": "GET"},
        {"name": "Face Detection", "url": "/api/face_detection/detect", "method": "POST"},
        {"name": "Camera Start", "url": "/api/face_detection/camera/start", "method": "POST"},
        {"name": "Camera Stop", "url": "/api/face_detection/camera/stop", "method": "POST"},
        {"name": "Camera Info", "url": "/api/face_detection/camera/info", "method": "GET"}
    ]
    
    st.subheader("📋 Mevcut Endpoint'ler")
    
    for endpoint in endpoints:
        with st.expander(f"{endpoint['method']} {endpoint['name']}"):
            st.code(f"URL: {endpoint['url']}")
            
            if st.button(f"Test Et - {endpoint['name']}", key=endpoint['url']):
                try:
                    if endpoint['method'] == 'GET':
                        response = requests.get(f"http://localhost:8000{endpoint['url']}")
                    else:
                        response = requests.post(f"http://localhost:8000{endpoint['url']}")
                    
                    st.write(f"**Status Code:** {response.status_code}")
                    
                    if response.headers.get('content-type', '').startswith('application/json'):
                        st.json(response.json())
                    else:
                        st.text(response.text)
                        
                except Exception as e:
                    st.error(f"Hata: {e}")

if __name__ == "__main__":
    main()