import cv2
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    edges = cv2.Canny(gray, 30, 100)
    cv2.imshow('Original', frame)
    cv2.imshow('Canny Edges', edges)
    if cv2.waitKey(1) & 0xFF == ord('n'):
        break
cap.release()
cv2.destroyAllWindows()