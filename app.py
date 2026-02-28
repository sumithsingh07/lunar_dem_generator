from flask import Flask, render_template, request, redirect, url_for
import os
from processor import DEMProcessor
from werkzeug.utils import secure_filename

app = Flask(__name__)
UPLOAD_FOLDER = 'static/input'
OUTPUT_FOLDER = 'static/output'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        if 'image' not in request.files:
            return redirect(request.url)
        file = request.files['image']
        if file.filename == '':
            return redirect(request.url)
        if file:
            filename = secure_filename(file.filename)
            input_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            output_path = os.path.join(OUTPUT_FOLDER, f"output_{filename}")

            file.save(input_path)

            # Process the image
            processor = DEMProcessor()
            processor.run(input_path, 'static/output')

            

            return render_template('index.html', input_image=input_path, output_image=output_path)

    return render_template('index.html', input_image=None, output_image=None)

if __name__ == '__main__':
    app.run(debug=True)
