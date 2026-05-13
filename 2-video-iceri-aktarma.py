import cv2
import time

#video ismi
video_name = "/home/furkan/Belgeler/Mindset/cv-ekim/videos/1.mp4"

#video içeri aktar
#capture --> cap
cap = cv2.VideoCapture(video_name)

print(cap)
print("Genislik:", cap.get(3))
print("Yükseklik:", cap.get(4))

if cap.isOpened() == False:
    print("Hata")

while True:
    ret, frame = cap.read()
    if ret == True:
        time.sleep(0.01)
        cv2.imshow("video", frame)
    else:
        break
    
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break
cap.release()
cv2.destroyAllWindows()