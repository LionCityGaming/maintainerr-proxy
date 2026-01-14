from flask import Flask, jsonify
import requests
import os

app = Flask(__name__)

# Allow configurable Maintainerr URL
MAINTAINERR_URL = os.getenv('MAINTAINERR_URL', 'http://localhost:6246')

@app.route('/stats')
def stats():
    try:
        # Get rules
        rules_response = requests.get(
            f'{MAINTAINERR_URL}/api/rules',
            timeout=5
        )
        rules_data = rules_response.json()

        # Get collections
        collections_response = requests.get(
            f'{MAINTAINERR_URL}/api/collections',
            timeout=5
        )
        collections_data = collections_response.json()

        # Count active vs inactive rules
        total_rules = len(rules_data)
        active_rules = sum(1 for r in rules_data if r.get('isActive', False))
        inactive_rules = total_rules - active_rules

        # Count active vs inactive collections
        total_collections = len(collections_data)
        active_collections = sum(1 for c in collections_data if c.get('isActive', False))
        inactive_collections = total_collections - active_collections

        # Get total media handled
        total_media_handled = sum(
            c.get('handledMediaAmount', 0)
            for c in collections_data
        )

        return jsonify({
            'total_rules': total_rules,
            'active_rules': active_rules,
            'inactive_rules': inactive_rules,
            'total_collections': total_collections,
            'active_collections': active_collections,
            'inactive_collections': inactive_collections,
            'media_handled': total_media_handled
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/health')
def health():
    return 'OK'

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
