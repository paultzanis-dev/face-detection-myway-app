import cv2

def detect_faces(input_path, output_path):
    img = cv2.imread(input_path)
    if img is None:
        raise Exception(f"Could not read image from {input_path}")
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
    faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30))
    for (x, y, w, h) in faces:
        cv2.rectangle(img, (x, y), (x+w, y+h), (0, 255, 0), 2)
    cv2.imwrite(output_path, img)
    return len(faces)

if __name__ == '__main__':
    # Test code only runs when you run face_detector.py directly
    num_faces = detect_faces('lena.jpg', 'output.jpg')
    print(f'Number of faces detected: {num_faces}')
    cv2.imshow('Face Detection on Lena', cv2.imread('output.jpg'))
    cv2.waitKey(0)
    cv2.destroyAllWindows()