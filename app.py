from flask import Flask, render_template, request, send_file, redirect, url_for
import os
from face_detector import detect_faces
from werkzeug.utils import secure_filename

app = Flask(__name__)

UPLOAD_FOLDER = 'uploads'
RESULT_FOLDER = 'results'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(RESULT_FOLDER, exist_ok=True)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/detect', methods=['POST'])
def detect():
    file = request.files['image']
    if not file:        return "No file uploaded!"
    filename = secure_filename(file.filename)
    print(f"Filename: {filename}")
    allowed_extensions = {'.png', '.jpg', '.jpeg', '.bmp'}
    file_ext = os.path.splitext(filename)[1].lower()
    print(f"Extension: {file_ext}") 
    if file_ext not in allowed_extensions:
        return f"Unsupported file type: {file_ext}. Please upload an image file (png, jpg, jpeg, bmp)."
    input_path = os.path.join(UPLOAD_FOLDER, filename)
    file.save(input_path)
    print(f"File saved to: {input_path}")
    output_path = os.path.join(RESULT_FOLDER, 'output_' + filename)
    if not os.path.exists(input_path):
        return f"File wasn't saved to {input_path}"
    print(f"File saved to: {input_path}")
    print(f"File size: {os.path.getsize(input_path)} bytes")
    output_path = os.path.join(RESULT_FOLDER, 'output_' + file.filename)
    try:
        num_faces = detect_faces(input_path, output_path)
        print(f"Faces detected: {num_faces}")
        print(f"Redirecting to result")
        return redirect(url_for('result', filename='output_' + filename, num_faces=num_faces))
    except Exception as e:
        print(f"ERROR: {str(e)}")
        return f"Error: {str(e)}"

@app.route('/result/<filename>')
def result(filename):
    num_faces = request.args.get('num_faces', '0')
    return render_template('result.html', filename=filename, num_faces=num_faces)

@app.route('/image/<filename>')
def get_image(filename):
    return send_file(os.path.join(RESULT_FOLDER, filename))


if __name__ == '__main__':
    app.run(debug=True, host='127.0.0.1', port=5000)