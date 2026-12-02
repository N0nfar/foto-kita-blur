import cv2
import mediapipe as mp
import pygame
import random
import numpy as np
# 1. Inisialisasi Audio dengan Pygame (Cukup 1 Kali)
pygame.mixer.init()
try:
pygame.mixer.music.load("Sal Priadi - Foto kita blur (Official Lyric
Video).mp3")
pygame.mixer.music.play(-1) # Loop terus menerus
print("Memutar: Sal Priadi - Foto Kita Blur")
except Exception as e:
print(f"File lagu tidak ditemukan: {e}")
# 2. Inisialisasi MediaPipe Hands
mp_hands = mp.solutions.hands
mp_drawing = mp.solutions.drawing_utils
hands = mp_hands.Hands(
static_image_mode=False,
max_num_hands=2,
min_detection_confidence=0.7,
min_tracking_confidence=0.7
)
# 3. Buka Kamera
cap = cv2.VideoCapture(0)
cyber_text = ["0x4F", "SYS_ON", "TRACK_OK", "NODES:21", "10101",
"CYBER_HAND"]
def is_scissors_pose(hand_landmarks):
# Telunjuk & Tengah lurus naik, Manis & Kelingking ditekuk
index_up = hand_landmarks.landmark[8].y <
hand_landmarks.landmark[6].y
middle_up = hand_landmarks.landmark[12].y <
hand_landmarks.landmark[10].y
ring_down = hand_landmarks.landmark[16].y >
hand_landmarks.landmark[14].y
pinky_down = hand_landmarks.landmark[20].y >
hand_landmarks.landmark[18].y
return index_up and middle_up and ring_down and pinky_down
while cap.isOpened():
ret, frame = cap.read()
if not ret:
break
frame = cv2.flip(frame, 1)
rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
results = hands.process(rgb_frame)
h, w, _ = frame.shape
scissors_detected = False
if results.multi_hand_landmarks:
for hand_landmarks in results.multi_hand_landmarks:
if is_scissors_pose(hand_landmarks):
scissors_detected = True

# Efek Blur jika pose Gunting terdeteksi
if scissors_detected:
frame = cv2.GaussianBlur(frame, (55, 55), 0)
if results.multi_hand_landmarks:
for hand_landmarks in results.multi_hand_landmarks:
# Gambar garis & titik tangan
mp_drawing.draw_landmarks(
frame,

hand_landmarks,

mp_hands.HAND_CONNECTIONS,
mp_drawing.DrawingSpec(color=(0, 255, 255), thickness=2,
circle_radius=4),
mp_drawing.DrawingSpec(color=(255, 0, 128), thickness=2)
)
# Teks koordinat di tiap ujung jari
finger_tips = [4, 8, 12, 16, 20]
for idx in finger_tips:
lm = hand_landmarks.landmark[idx]
cx, cy = int(lm.x * w), int(lm.y * h)

cv2.putText(frame, f"X:{cx} Y:{cy}", (cx + 10, cy - 10),
cv2.FONT_HERSHEY_SIMPLEX, 0.4, (0, 255, 0),
1)
random_code = random.choice(cyber_text)
cv2.putText(frame, f"<{random_code}>", (cx + 10, cy +
10),
cv2.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 0),
1)
# Teks informasi di layar
cv2.putText(frame, "Playing: Sal Priadi - Foto Kita Blur", (10, 30),
cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
status = "EFFECT BLUR NYA ACTIVE KAN" if scissors_detected else
"JANGAN BERHARAP KALO BELUM JELAS"
cv2.putText(frame, status, (10, 60),
cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255) if
scissors_detected else (0, 0, 255), 2)
cv2.imshow("Hand Landmark - Blur on Scissors", frame)
# Tekan 'q' untuk menutup
if cv2.waitKey(1) & 0xFF == ord('q'):
break
cap.release()
cv2.destroyAllWindows()
pygame.mixer.music.stop()
