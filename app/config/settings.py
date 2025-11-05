"""
Uygulama Konfigürasyonu
Environment variable'lardan konfigürasyon okur.
"""

import os
from pathlib import Path
from dotenv import load_dotenv

# .env dosyasını yükle
load_dotenv()

class Config:
    """Ana konfigürasyon sınıfı"""
    
    # Flask Ayarları
    SECRET_KEY = os.getenv('SECRET_KEY', 'dev-secret-key-change-in-production')
    FLASK_APP = os.getenv('FLASK_APP', 'run.py')
    FLASK_ENV = os.getenv('FLASK_ENV', 'development')
    DEBUG = os.getenv('DEBUG', 'True').lower() == 'true'
    PORT = int(os.getenv('PORT', 5000))
    
    # Veritabanı Ayarları
    MONGODB_URL = os.getenv('MONGODB_URL', 'mongodb://localhost:27017/')
    MONGODB_DATABASE = os.getenv('MONGODB_DATABASE', 'facesecure')
    
    # JWT Ayarları
    JWT_SECRET_KEY = os.getenv('JWT_SECRET_KEY', 'jwt-secret-key-change-in-production')
    JWT_ACCESS_TOKEN_EXPIRES = int(os.getenv('JWT_ACCESS_TOKEN_EXPIRES', 3600))
    JWT_REFRESH_TOKEN_EXPIRES = int(os.getenv('JWT_REFRESH_TOKEN_EXPIRES', 2592000))
    
    # Yüz Tanıma Ayarları
    FACE_DETECTION_CONFIDENCE = float(os.getenv('FACE_DETECTION_CONFIDENCE', 0.5))
    FACE_RECOGNITION_THRESHOLD = float(os.getenv('FACE_RECOGNITION_THRESHOLD', 0.75))
    EMBEDDING_DIMENSION = int(os.getenv('EMBEDDING_DIMENSION', 128))
    
    # Dosya Yolu Ayarları
    PROJECT_ROOT = Path(__file__).parent.parent.parent
    TEMP_UPLOAD_FOLDER = PROJECT_ROOT / os.getenv('TEMP_UPLOAD_FOLDER', 'data/temp/')
    USER_DATA_FOLDER = PROJECT_ROOT / os.getenv('USER_DATA_FOLDER', 'data/users/')
    FACENET_MODEL_PATH = PROJECT_ROOT / os.getenv('FACENET_MODEL_PATH', 'models/facenet/facenet_keras.h5')
    
    # Güvenlik Ayarları
    MAX_FILE_SIZE = int(os.getenv('MAX_FILE_SIZE', 10485760))  # 10MB
    ADMIN_USERNAME = os.getenv('ADMIN_USERNAME', 'admin')
    ADMIN_PASSWORD = os.getenv('ADMIN_PASSWORD', 'admin123')
    
    # Performans Ayarları
    MAX_CONCURRENT_ENROLLMENTS = int(os.getenv('MAX_CONCURRENT_ENROLLMENTS', 3))
    ENROLLMENT_TIMEOUT = int(os.getenv('ENROLLMENT_TIMEOUT', 300))
    DETECTION_FRAME_RATE = int(os.getenv('DETECTION_FRAME_RATE', 10))
    
    # Logging Ayarları
    LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')
    LOG_FILE = PROJECT_ROOT / os.getenv('LOG_FILE', 'logs/facesecure.log')
    
    # Model Ayarları
    USE_PCA_REDUCTION = os.getenv('USE_PCA_REDUCTION', 'False').lower() == 'true'
    PCA_COMPONENTS = int(os.getenv('PCA_COMPONENTS', 64))
    
    # Frontend Ayarları
    STREAMLIT_PORT = int(os.getenv('STREAMLIT_PORT', 8501))
    CAMERA_DEVICE_ID = int(os.getenv('CAMERA_DEVICE_ID', 0))
