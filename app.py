from flask import Flask, render_template, request
import os

app = Flask(__name__)

UPLOAD_FOLDER = 'static/uploads'
OUTPUT_FOLDER = 'static/output'

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload():
    person = request.files['person']
    cloth = request.files['cloth']

    person_path = os.path.join(UPLOAD_FOLDER, "person.jpg")
    cloth_path = os.path.join(UPLOAD_FOLDER, "cloth.jpg")

    person.save(person_path)
    cloth.save(cloth_path)

    # Copy into dataset folder
    os.system(f'cp {person_path} dataset/image/person.jpg')
    os.system(f'cp {cloth_path} dataset/cloth/cloth.jpg')

    # Run model
    os.system('python scripts/run_model.py')

    return render_template('result.html')

if __name__ == "__main__":
    app.run(debug=True)