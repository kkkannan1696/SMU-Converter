"""
SMU Presentation Converter - Web Application
"""
from flask import Flask, render_template, request, send_file, jsonify, session
from werkzeug.utils import secure_filename
import os
import uuid
import zipfile
from datetime import datetime
from converter import convert
import time

app = Flask(__name__)
app.secret_key = os.urandom(24)
app.config['MAX_CONTENT_LENGTH'] = 100 * 1024 * 1024
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['OUTPUT_FOLDER'] = 'outputs'
app.config['SEND_FILE_MAX_AGE_DEFAULT'] = 0  # Disable static file caching

os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
os.makedirs(app.config['OUTPUT_FOLDER'], exist_ok=True)

TEMPLATE = "SMU 2024 template final .pptx"

@app.after_request
def add_header(response):
    """Add headers to prevent caching of static files"""
    response.headers['Cache-Control'] = 'no-cache, no-store, must-revalidate, public, max-age=0'
    response.headers['Pragma'] = 'no-cache'
    response.headers['Expires'] = '0'
    return response

def get_session_folder(folder_type):
    if 'session_id' not in session:
        session['session_id'] = str(uuid.uuid4())
    folder = os.path.join(app.config[folder_type], session['session_id'])
    os.makedirs(folder, exist_ok=True)
    return folder

@app.route('/')
def index():
    # Use timestamp for cache busting
    cache_bust = str(int(time.time()))
    response = app.make_response(render_template('index.html', cache_bust=cache_bust))
    # Prevent caching
    response.headers['Cache-Control'] = 'no-cache, no-store, must-revalidate'
    response.headers['Pragma'] = 'no-cache'
    response.headers['Expires'] = '0'
    return response

@app.route('/upload', methods=['POST'])
def upload():
    try:
        print("Upload request received")
        print(f"Files in request: {request.files}")
        
        if 'files[]' not in request.files:
            print("No files[] in request")
            return jsonify({'error': 'No files uploaded'}), 400
        
        files = request.files.getlist('files[]')
        print(f"Number of files: {len(files)}")
        
        upload_folder = get_session_folder('UPLOAD_FOLDER')
        print(f"Upload folder: {upload_folder}")
        
        # Clear old files
        for f in os.listdir(upload_folder):
            os.remove(os.path.join(upload_folder, f))
        
        uploaded = []
        for file in files:
            print(f"Processing file: {file.filename}")
            if file and file.filename and file.filename.endswith(('.pptx', '.ppt')):
                filename = secure_filename(file.filename)
                filepath = os.path.join(upload_folder, filename)
                file.save(filepath)
                uploaded.append(filename)
                print(f"Saved: {filename}")
        
        if not uploaded:
            return jsonify({'error': 'No valid PowerPoint files uploaded'}), 400
        
        print(f"Upload successful: {uploaded}")
        return jsonify({'success': True, 'files': uploaded, 'count': len(uploaded)})
    except Exception as e:
        print(f"Upload error: {e}")
        import traceback
        traceback.print_exc()
        return jsonify({'error': str(e)}), 500

@app.route('/convert', methods=['POST'])
def convert_files():
    try:
        print("Convert request received")
        upload_folder = get_session_folder('UPLOAD_FOLDER')
        output_folder = get_session_folder('OUTPUT_FOLDER')
        
        print(f"Upload folder: {upload_folder}")
        print(f"Output folder: {output_folder}")
        
        # Clear old outputs
        for f in os.listdir(output_folder):
            os.remove(os.path.join(output_folder, f))
        
        files = [f for f in os.listdir(upload_folder) if f.endswith(('.pptx', '.ppt'))]
        print(f"Files to convert: {files}")
        
        if not files:
            return jsonify({'error': 'No files to convert'}), 400
        
        converted = []
        errors = []
        
        for filename in files:
            try:
                print(f"Converting: {filename}")
                input_path = os.path.join(upload_folder, filename)
                output_filename = f"SMU_Template_{filename}"
                output_path = os.path.join(output_folder, output_filename)
                
                convert(TEMPLATE, input_path, output_path)
                converted.append(output_filename)
                print(f"Converted: {output_filename}")
            except Exception as e:
                print(f"Error converting {filename}: {e}")
                import traceback
                traceback.print_exc()
                errors.append(f"{filename}: {str(e)}")
        
        print(f"Conversion complete. Success: {len(converted)}, Errors: {len(errors)}")
        return jsonify({
            'success': True,
            'converted': converted,
            'errors': errors,
            'count': len(converted)
        })
    except Exception as e:
        print(f"Convert error: {e}")
        import traceback
        traceback.print_exc()
        return jsonify({'error': str(e)}), 500

@app.route('/download/<filename>')
def download(filename):
    output_folder = get_session_folder('OUTPUT_FOLDER')
    filepath = os.path.join(output_folder, secure_filename(filename))
    return send_file(filepath, as_attachment=True, download_name=filename)

@app.route('/download-all')
def download_all():
    output_folder = get_session_folder('OUTPUT_FOLDER')
    files = [f for f in os.listdir(output_folder) if f.endswith('.pptx')]
    
    zip_name = f"SMU_Converted_{datetime.now().strftime('%Y%m%d_%H%M%S')}.zip"
    zip_path = os.path.join(output_folder, zip_name)
    
    with zipfile.ZipFile(zip_path, 'w') as zipf:
        for f in files:
            zipf.write(os.path.join(output_folder, f), f)
    
    return send_file(zip_path, as_attachment=True, download_name=zip_name)

if __name__ == '__main__':
    import os
    port = int(os.environ.get('PORT', 8888))
    app.run(host='0.0.0.0', port=port, debug=False)