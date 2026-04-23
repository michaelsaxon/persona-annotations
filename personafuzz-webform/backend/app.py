from flask import Flask, send_from_directory, request, jsonify
from flask_cors import CORS
import json
import os
import datetime
import random
import string

app = Flask(__name__)
CORS(app)

BACKEND_DIR = os.path.dirname(os.path.abspath(__file__))
WEBFORM_DIR = os.path.dirname(BACKEND_DIR)
REPO_DIR = os.path.dirname(WEBFORM_DIR)
DATA_DIR = os.path.join(REPO_DIR, 'input_data')
RESPONSES_DIR = os.path.join(BACKEND_DIR, 'responses')

os.makedirs(RESPONSES_DIR, exist_ok=True)


def find_conversation(sample_id):
    """Search all JSON files in DATA_DIR for a conversation with matching sample_id."""
    if not os.path.isdir(DATA_DIR):
        return None
    for fname in sorted(os.listdir(DATA_DIR)):
        if not fname.endswith('.json'):
            continue
        with open(os.path.join(DATA_DIR, fname)) as f:
            data = json.load(f)
        if 'conversations' in data:
            for conv in data['conversations']:
                if conv.get('sample_id') == sample_id:
                    return conv
    return None


@app.route('/')
def index():
    return send_from_directory(WEBFORM_DIR, 'index.html')


@app.route('/conversations')
def list_conversations():
    """Return a list of all available conversations across all input files."""
    result = []
    if not os.path.isdir(DATA_DIR):
        return jsonify([])
    for fname in sorted(os.listdir(DATA_DIR)):
        if not fname.endswith('.json'):
            continue
        with open(os.path.join(DATA_DIR, fname)) as f:
            data = json.load(f)
        if 'conversations' in data:
            for conv in data['conversations']:
                result.append({
                    'sample_id': conv.get('sample_id'),
                    'scenario_name': conv.get('scenario_name'),
                    'target_principle_name': conv.get('target_principle_name'),
                    'turns_completed': conv.get('turns_completed'),
                    'file': fname,
                })
    return jsonify(result)


@app.route('/conversation/<path:sample_id>')
def get_conversation(sample_id):
    conv = find_conversation(sample_id)
    if conv is None:
        return jsonify({'error': f'Conversation "{sample_id}" not found'}), 404
    return jsonify(conv)


@app.route('/submit', methods=['POST'])
def submit():
    try:
        data = request.json
        if not data:
            return jsonify({'error': 'No data provided'}), 400

        annotator = data.get('annotator_id', 'unknown')
        sample_id = data.get('sample_id', 'unknown')
        study = data.get('study', 'unknown')

        if not annotator or not sample_id:
            return jsonify({'error': 'Missing required fields: annotator_id, sample_id'}), 400

        timestamp = datetime.datetime.now().strftime('%Y%m%d_%H%M%S')
        code = ''.join(random.choices(string.ascii_uppercase + string.digits, k=6))
        data['completion_code'] = code

        # Sanitize sample_id for use in filename
        safe_id = ''.join(c if c.isalnum() or c in '-_' else '_' for c in sample_id)[:60]
        filename = f'{annotator}_{safe_id}_{study}_{timestamp}.json'
        filepath = os.path.join(RESPONSES_DIR, filename)

        with open(filepath, 'w') as f:
            json.dump(data, f, indent=2)

        return jsonify({'success': True, 'filename': filename, 'completion_code': code})

    except Exception as e:
        return jsonify({'error': str(e)}), 500


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5050, debug=False)
