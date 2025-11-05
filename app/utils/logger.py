"""
Merkezi Logging Sistemi
"""

import logging
import json
from datetime import datetime
from pathlib import Path
from app.config.settings import Config

class JSONFormatter(logging.Formatter):
    """JSON formatında log çıktısı için formatter"""
    
    def format(self, record):
        log_entry = {
            'timestamp': datetime.utcnow().isoformat(),
            'level': record.levelname,
            'logger': record.name,
            'message': record.getMessage(),
            'module': record.module,
            'function': record.funcName,
            'line': record.lineno
        }
        
        return json.dumps(log_entry, ensure_ascii=False)

def setup_logging(app):
    """Logging sistemini konfigüre et"""
    
    # Log klasörünü oluştur
    Config.LOG_FILE.parent.mkdir(parents=True, exist_ok=True)
    
    # Ana logger
    logger = logging.getLogger('facesecure')
    logger.setLevel(getattr(logging, Config.LOG_LEVEL))
    
    # Console handler
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    console_formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    console_handler.setFormatter(console_formatter)
    
    # File handler (JSON format)
    file_handler = logging.FileHandler(Config.LOG_FILE, encoding='utf-8')
    file_handler.setLevel(getattr(logging, Config.LOG_LEVEL))
    file_handler.setFormatter(JSONFormatter())
    
    # Handler'ları ekle
    logger.addHandler(console_handler)
    logger.addHandler(file_handler)
    
    # Flask logger'ını ayarla
    app.logger.handlers = logger.handlers
    app.logger.setLevel(logger.level)
    
    return logger

def get_logger(name):
    """Belirli bir modül için logger döndür"""
    return logging.getLogger(f'facesecure.{name}')
