import streamlit as st
import numpy as np
import cv2
from PIL import Image
import time
from ultralytics import YOLO
import easyocr

# Configuration de la page
st.set_page_config(page_title="AI Image Analysis", layout="wide")

# Chargement des modèles
@st.cache_resource
def load_models():
    # Charger le modèle YOLOv8
    yolo_model = YOLO('runs/detect/train3/weights/best.pt')
    # Charger le modèle EasyOCR
    ocr_reader = easyocr.Reader(['fr', 'en'])
    return yolo_model, ocr_reader

# Interface utilisateur
st.title("🖼️ AI Image Analysis Studio")
st.write("Téléchargez une image pour détecter les objets et le texte")

# Paramètres dans la sidebar
with st.sidebar:
    st.header("Paramètres")
    confidence_threshold = st.slider(
        "Seuil de confiance minimum",
        min_value=0.0, max_value=1.0, value=0.5, step=0.05
    )
    st.subheader("Options de détection")
    detect_objects = st.checkbox("Détection d'objets", value=True)
    detect_text = st.checkbox("Détection de texte", value=True)

# Téléchargement de l'image
uploaded_file = st.file_uploader("Choisissez une image...", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    # Lecture de l'image
    file_bytes = np.asarray(bytearray(uploaded_file.read()), dtype=np.uint8)
    image = cv2.imdecode(file_bytes, cv2.IMREAD_COLOR)
    image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    
    # Affichage de l'image originale
    st.image(image_rgb, caption="Image originale", width='stretch')
    
    if st.button("Analyser l'image", type="primary"):
        with st.spinner("Analyse en cours..."):
            result_image = image_rgb.copy()
            detections = []
            text_detections = []
            
            # Charger les modèles
            yolo_model, ocr_reader = load_models()
            st.write("Classes du modèle :", yolo_model.names)
            # Détection d'objets
            if detect_objects:
                results = yolo_model(image_rgb, conf=confidence_threshold)
                for result in results:
                    for box in result.boxes:
                        x1, y1, x2, y2 = map(int, box.xyxy[0])
                        conf = float(box.conf[0])
                        cls = int(box.cls[0])
                        label = f"{yolo_model.names[cls]} {conf:.2f}"
                        
                        # Dessiner la boîte
                        cv2.rectangle(result_image, (x1, y1), (x2, y2), (0, 255, 0), 2)
                        cv2.putText(result_image, label, (x1, y1 - 10),
                                  cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
                        
                        detections.append({
                            'type': 'objet',
                            'label': yolo_model.names[cls],
                            'confidence': f"{conf*100:.1f}%",
                            'position': f"({x1}, {y1}, {x2}, {y2})"
                        })
            
            # Détection de texte
            if detect_text:
                gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
                text_results = ocr_reader.readtext(gray)
                
                for (bbox, text, prob) in text_results:
                    if prob >= confidence_threshold:
                        x1, y1 = map(int, bbox[0])
                        x2, y2 = map(int, bbox[2])
                        
                        # Dessiner la boîte de texte
                        cv2.rectangle(result_image, (x1, y1), (x2, y2), (0, 0, 255), 2)
                        label = f"{text} ({prob:.2f})"
                        cv2.putText(result_image, label, (x1, y1 - 10),
                                  cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 255), 1)
                        
                        text_detections.append({
                            'type': 'texte',
                            'contenu': text,
                            'confiance': f"{prob*100:.1f}%",
                            'position': f"({x1}, {y1}, {x2}, {y2})"
                        })
            
            # Afficher les résultats
            st.image(result_image, caption="Résultats de l'analyse", width='stretch')
            
            # Afficher les détections
            if detections or text_detections:
                st.subheader("Détections")
                all_detections = detections + text_detections
                st.table(all_detections)
            else:
                st.warning("Aucune détection avec le niveau de confiance sélectionné.")

# Section d'aide
with st.expander("Comment utiliser cette application"):
    st.markdown("""
    1. Téléchargez une image
    2. Ajustez les paramètres si nécessaire
    3. Cliquez sur "Analyser l'image"
    4. Les objets seront entourés en vert, le texte en rouge
    5. Les résultats détaillés s'afficheront en dessous
    """)