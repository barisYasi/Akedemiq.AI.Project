"""
FaceSecure Ana Çalıştırma Dosyası
Bu dosya Flask uygulamasını başlatır ve tüm servisleri koordine eder.
"""

import os
import sys
from pathlib import Path


PROJECT_ROOT = Path(__file__).parent
sys.path.insert(0, str(PROJECT_ROOT))

from app import create_app
from app.config.settings import Config

def main():
    """Ana uygulama başlatma fonksiyonu"""
    

    required_dirs = [
        'logs',
        'data/users',
        'data/temp',
        'models/facenet'
    ]
    
    for dir_path in required_dirs:
        Path(dir_path).mkdir(parents=True, exist_ok=True)
    
    app = create_app()
    
    if Config.DEBUG:
        print("🚀 FaceSecure başlatılıyor...")
        print(f"📁 Proje dizini: {PROJECT_ROOT}")
        print(f"🔧 Ortam: {'Geliştirme' if Config.FLASK_ENV == 'development' else 'Üretim'}")
        print(f"🔌 Port: {Config.PORT}")
        print(f"💾 Veritabanı: {Config.MONGODB_DATABASE}")
    
    app.run(
        host='0.0.0.0',
        port=Config.PORT,
        debug=Config.DEBUG,
        threaded=True
    )

if __name__ == '__main__':
    main()
