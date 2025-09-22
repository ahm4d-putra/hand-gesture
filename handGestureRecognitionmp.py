import cv2
import mediapipe as mp

# manggil mediapipe
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=2,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7)
mp_drawing = mp.solutions.drawing_utils

def detect_gesture(hand_landmarks):
    landmarks = hand_landmarks.landmark
    
    # Deteksi jari yang terangkat
    thumb_tip = landmarks[4]
    thumb_ip = landmarks[3]
    index_tip = landmarks[8]
    index_pip = landmarks[6]
    middle_tip = landmarks[12]
    middle_pip = landmarks[10]
    ring_tip = landmarks[16]
    ring_pip = landmarks[14]
    pinky_tip = landmarks[20]
    pinky_pip = landmarks[18]
    
    # detect jari yang keangkat
    thumb_up = thumb_tip.y < thumb_ip.y
    index_up = index_tip.y < index_pip.y
    middle_up = middle_tip.y < middle_pip.y
    ring_up = ring_tip.y < ring_pip.y
    pinky_up = pinky_tip.y < pinky_pip.y
    
    # Deteksi gestur berdasarkan pola jari
    if not index_up and not middle_up and not ring_up and not pinky_up and thumb_up:
        return "Perkenalkan"  
    elif index_up and middle_up and not ring_up and not pinky_up:
        return "Saya"  
    elif index_up and not middle_up and not ring_up and not pinky_up:
        return "Ahmad"  
    elif index_up and not middle_up and not ring_up and pinky_up and not thumb_up:
        return "Putra"  
    elif index_up and middle_up and ring_up and pinky_up:
        return "Ramadhan"  
    elif not index_up and not middle_up and not ring_up and not pinky_up and not thumb_up:
        return "Terimakasih"  
    else:
        return "gestur tidak dikenali"  # Gestur tidak dikenal

# add webcam
cap = cv2.VideoCapture(0)

# variabel menyimpan gestur
current_gesture = ""

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break
    
    # Flip frame horizontal untuk mirror effect
    frame = cv2.flip(frame, 1)
    
    # Konversi BGR ke RGB
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    
    # Proses deteksi tangan
    results = hands.process(rgb_frame)
    
    # Reset gestur setiap frame
    current_gesture = ""
    
    # Gambar landmark dan deteksi gestur
    if results.multi_hand_landmarks:
        for hand_landmarks in results.multi_hand_landmarks:
            # Gambar landmark tangan
            mp_drawing.draw_landmarks(
                frame, hand_landmarks, mp_hands.HAND_CONNECTIONS,
                mp_drawing.DrawingSpec(color=(0, 255, 0), thickness=2, circle_radius=2),
                mp_drawing.DrawingSpec(color=(0, 0, 255), thickness=2))
            
            # Deteksi gestur
            gesture = detect_gesture(hand_landmarks)
            
            # Simpan gestur yang terdeteksi
            if gesture != "❓":
                current_gesture = gesture
    
    # Tampilkan teks gestur di posisi tetap (bagian atas tengah)
    if current_gesture:
        # Hitung ukuran teks untuk penempatan di tengah
        font_scale = 2.0
        thickness = 4
        text_size = cv2.getTextSize(current_gesture, cv2.FONT_HERSHEY_SIMPLEX, font_scale, thickness)[0]
        text_x = (frame.shape[1] - text_size[0]) // 2
        text_y = 80  # Posisi y dari atas
        
        # Tampilkan teks gestur
        cv2.putText(frame, current_gesture, (text_x, text_y), 
                    cv2.FONT_HERSHEY_SIMPLEX, font_scale, (255, 255, 255), thickness)
    
    # wm nama gua
    watermark_text = "Ahmad Putra Ramadhan"
    cv2.putText(frame, watermark_text, (20, frame.shape[0] - 20), 
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)
    
    # Tampilkan frame
    cv2.imshow('- Ahmad Putra Ramadhan - ', frame)
    
    # Tekan ESC untuk keluar
    if cv2.waitKey(5) & 0xFF == 27:
        break

# Bersihkan
cap.release()
cv2.destroyAllWindows()