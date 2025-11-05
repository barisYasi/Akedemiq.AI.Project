"""
Yüz Algılama Servisi
OpenCV ve MediaPipe kullanarak yüz algılama işlemleri yapar.
"""

import cv2
import numpy as np
import mediapipe as mp
from typing import List, Tuple, Optional, Dict, Any
import logging
from pathlib import Path

from app.config.settings import Config
from app.utils.logger import get_logger

logger = get_logger('face_detection')

class FaceDetectionService:
    """MediaPipe tabanlı yüz algılama servisi"""
    
    def __init__(self):
        """Face detection service'i initialize et"""
        self.mp_face_detection = mp.solutions.face_detection
        self.mp_drawing = mp.solutions.drawing_utils
        
        # MediaPipe face detection modeli
        self.face_detection = self.mp_face_detection.FaceDetection(
            model_selection=0,  # 0: kısa menzil, 1: tam menzil
            min_detection_confidence=Config.FACE_DETECTION_CONFIDENCE
        )
        
        self.is_initialized = True
        logger.info("✅ MediaPipe face detection servisi başlatıldı")
    
    def detect_faces(self, image: np.ndarray) -> List[Dict[str, Any]]:
        """
        Görüntüde yüzleri algıla
        
        Args:
            image: BGR formatında OpenCV image
            
        Returns:
            List of face detections with bounding boxes and confidence
        """
        if not self.is_initialized:
            logger.error("❌ Face detection servisi initialize edilmemiş")
            return []
        
        try:
            # BGR to RGB dönüşümü (MediaPipe RGB bekler)
            rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
            
            # MediaPipe ile yüz algılama
            results = self.face_detection.process(rgb_image)
            
            faces = []
            if results.detections:
                h, w = image.shape[:2]
                
                for detection in results.detections:
                    # Confidence score
                    confidence = detection.score[0]
                    
                    # Bounding box koordinatları (normalized -> pixel)
                    bbox = detection.location_data.relative_bounding_box
                    
                    x = int(bbox.xmin * w)
                    y = int(bbox.ymin * h)
                    width = int(bbox.width * w)
                    height = int(bbox.height * h)
                    
                    # Key points (6 nokta: sağ göz, sol göz, burun ucu, ağız merkezi, sağ kulak, sol kulak)
                    keypoints = []
                    if hasattr(detection.location_data, 'relative_keypoints'):
                        for keypoint in detection.location_data.relative_keypoints:
                            kp_x = int(keypoint.x * w)
                            kp_y = int(keypoint.y * h)
                            keypoints.append((kp_x, kp_y))
                    
                    face_info = {
                        'bbox': {
                            'x': x,
                            'y': y,
                            'width': width,
                            'height': height
                        },
                        'confidence': float(confidence),
                        'keypoints': keypoints,
                        'area': width * height,
                        'center': (x + width // 2, y + height // 2)
                    }
                    
                    faces.append(face_info)
                
                logger.debug(f"🎯 {len(faces)} yüz algılandı")
            else:
                logger.debug("👤 Hiç yüz algılanmadı")
            
            return faces
            
        except Exception as e:
            logger.error(f"❌ Yüz algılama hatası: {e}")
            return []
    
    def detect_faces_in_frame(self, frame: np.ndarray, draw_landmarks: bool = False) -> Tuple[List[Dict], np.ndarray]:
        """
        Video frame'inde yüz algılama yap ve çiz
        
        Args:
            frame: Video frame
            draw_landmarks: Landmark'ları çizmek için
            
        Returns:
            Tuple of (faces, annotated_frame)
        """
        faces = self.detect_faces(frame)
        annotated_frame = frame.copy()
        
        if draw_landmarks and faces:
            for face in faces:
                bbox = face['bbox']
                confidence = face['confidence']
                
                # Bounding box çiz
                cv2.rectangle(
                    annotated_frame,
                    (bbox['x'], bbox['y']),
                    (bbox['x'] + bbox['width'], bbox['y'] + bbox['height']),
                    (0, 255, 0),  # Yeşil
                    2
                )
                
                # Confidence score yaz
                cv2.putText(
                    annotated_frame,
                    f"{confidence:.2f}",
                    (bbox['x'], bbox['y'] - 10),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.7,
                    (0, 255, 0),
                    2
                )
                
                # Key points çiz
                for point in face.get('keypoints', []):
                    cv2.circle(annotated_frame, point, 3, (255, 0, 0), -1)
        
        return faces, annotated_frame
    
    def extract_face_region(self, image: np.ndarray, bbox: Dict[str, int], padding: float = 0.2) -> Optional[np.ndarray]:
        """
        Yüz bölgesini crop et
        
        Args:
            image: Kaynak görüntü
            bbox: Bounding box bilgisi
            padding: Yüz etrafında ekstra alan (0.2 = %20)
            
        Returns:
            Cropped face region veya None
        """
        try:
            h, w = image.shape[:2]
            
            # Padding ile genişletilmiş bbox hesapla
            x, y = bbox['x'], bbox['y']
            width, height = bbox['width'], bbox['height']
            
            pad_w = int(width * padding)
            pad_h = int(height * padding)
            
            x1 = max(0, x - pad_w)
            y1 = max(0, y - pad_h)
            x2 = min(w, x + width + pad_w)
            y2 = min(h, y + height + pad_h)
            
            # Face region'u crop et
            face_region = image[y1:y2, x1:x2]
            
            if face_region.size == 0:
                logger.warning("⚠️ Face region crop edilemedi")
                return None
            
            return face_region
            
        except Exception as e:
            logger.error(f"❌ Face region extraction hatası: {e}")
            return None
    
    def validate_face_quality(self, face_info: Dict[str, Any], min_size: int = 50) -> Dict[str, Any]:
        """
        Yüz kalitesini değerlendir
        
        Args:
            face_info: Yüz bilgisi
            min_size: Minimum yüz boyutu
            
        Returns:
            Quality assessment sonuçları
        """
        quality_score = 0.0
        issues = []
        
        # Confidence kontrolü
        confidence = face_info.get('confidence', 0)
        if confidence >= 0.8:
            quality_score += 30
        elif confidence >= 0.6:
            quality_score += 20
            issues.append("Düşük güven skoru")
        else:
            issues.append("Çok düşük güven skoru")
        
        # Boyut kontrolü
        bbox = face_info.get('bbox', {})
        face_area = bbox.get('width', 0) * bbox.get('height', 0)
        
        if face_area >= min_size * min_size:
            quality_score += 25
        else:
            issues.append(f"Yüz çok küçük (min: {min_size}x{min_size})")
        
        # Aspect ratio kontrolü (yüz oranları)
        width = bbox.get('width', 0)
        height = bbox.get('height', 0)
        
        if height > 0:
            aspect_ratio = width / height
            if 0.6 <= aspect_ratio <= 1.2:  # Normal yüz oranları
                quality_score += 25
            else:
                issues.append("Anormal yüz oranları")
        
        # Keypoint kontrolü
        keypoints = face_info.get('keypoints', [])
        if len(keypoints) >= 4:  # En az 4 keypoint
            quality_score += 20
        elif len(keypoints) >= 2:
            quality_score += 10
            issues.append("Az sayıda keypoint")
        else:
            issues.append("Keypoint bulunamadı")
        
        return {
            'quality_score': min(100, quality_score),
            'is_good_quality': quality_score >= 70,
            'issues': issues,
            'confidence': confidence,
            'face_area': face_area
        }
    
    def __del__(self):
        """Cleanup"""
        if hasattr(self, 'face_detection'):
            self.face_detection.close()