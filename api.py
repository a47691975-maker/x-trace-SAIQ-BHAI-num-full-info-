import os
import requests
from flask import Flask, request, jsonify

app = Flask(__name__)

# 🔑 Teri API Key
VALID_KEY = "SAIQ"

# Original API details
ORIGINAL_API_URL = "https://sbsakib.eu.cc/apis/num_info_v1"
ORIGINAL_KEY = "Adarsh_Aman-paid"

@app.route('/')
def home():
    return jsonify({
        "status": True,
        "message": "Number Info API is working!",
        "developer": "@x_TRACEOWNER",
        "credit": "@x_TRACEOWNER",
        "endpoints": {
            "info": "/apis/num_info_v1?key=YOUR_KEY&num=PHONE_NUMBER"
        },
        "example": "/apis/num_info_v1?key=SAIQ&num=9006640786"
    })

@app.route('/apis/num_info_v1')
def num_info():
    # Get parameters
    key = request.args.get('key')
    num = request.args.get('num')
    
    # 🔐 Key verify
    if not key:
        return jsonify({
            "status": False,
            "error": "Missing API Key!",
            "developer": "@x_TRACEOWNER",
            "credit": "@x_TRACEOWNER"
        }), 400
        
    if key != VALID_KEY:
        return jsonify({
            "status": False,
            "error": "Invalid API Key!",
            "developer": "@x_TRACEOWNER",
            "credit": "@x_TRACEOWNER"
        }), 401
    
    if not num:
        return jsonify({
            "status": False,
            "error": "Enter Mobile Number",
            "developer": "@x_TRACEOWNER",
            "credit": "@x_TRACEOWNER"
        }), 400
    
    # Validate phone number (10 digits)
    if not num.isdigit() or len(num) != 10:
        return jsonify({
            "status": False,
            "error": "Invalid phone number! Must be 10 digits.",
            "developer": "@x_TRACEOWNER",
            "credit": "@x_TRACEOWNER"
        }), 400
    
    # Forward to original API
    params = {
        'key': ORIGINAL_KEY,
        'num': num
    }
    
    try:
        response = requests.get(ORIGINAL_API_URL, params=params, timeout=15)
        response.raise_for_status()
        data = response.json()
        
        # 🔥 Clean response - remove all SB-SAKIB references
        if isinstance(data, dict):
            # Check if result is empty
            if 'result' in data:
                if data['result'] == "" or data['result'] == {} or data['result'] == []:
                    return jsonify({
                        "status": False,
                        "message": "Phone number not found",
                        "developer": "@x_TRACEOWNER",
                        "credit": "@x_TRACEOWNER"
                    }), 404
            
            # Remove developer from all levels
            def remove_developer(obj):
                if isinstance(obj, dict):
                    obj.pop('developer', None)
                    for value in obj.values():
                        remove_developer(value)
                elif isinstance(obj, list):
                    for item in obj:
                        remove_developer(item)
                return obj
            
            data = remove_developer(data)
            
            # Add branding
            data['developer'] = '@x_TRACEOWNER'
            data['credit'] = '@x_TRACEOWNER'
            
            return jsonify(data)
        
        # If data is not a dict
        return jsonify({
            "status": False,
            "message": "Phone number not found",
            "developer": "@x_TRACEOWNER",
            "credit": "@x_TRACEOWNER"
        }), 404
        
    except requests.exceptions.Timeout:
        return jsonify({
            "status": False,
            "error": "Server is busy! Please try again after some time.",
            "developer": "@x_TRACEOWNER",
            "credit": "@x_TRACEOWNER"
        }), 504
        
    except requests.exceptions.ConnectionError:
        return jsonify({
            "status": False,
            "error": "Network issue! Please check your connection.",
            "developer": "@x_TRACEOWNER",
            "credit": "@x_TRACEOWNER"
        }), 503
        
    except requests.exceptions.RequestException as e:
        return jsonify({
            "status": False,
            "error": "Service temporarily unavailable. Please try again later.",
            "developer": "@x_TRACEOWNER",
            "credit": "@x_TRACEOWNER"
        }), 500
        
    except Exception as e:
        return jsonify({
            "status": False,
            "error": "Something went wrong. Please try again later.",
            "developer": "@x_TRACEOWNER",
            "credit": "@x_TRACEOWNER"
        }), 500

@app.route('/apis/num_info_v1/<path:path>')
def catch_all(path):
    return jsonify({
        "status": False,
        "error": "Invalid endpoint. Use /apis/num_info_v1?key=YOUR_KEY&num=PHONE_NUMBER",
        "developer": "@x_TRACEOWNER",
        "credit": "@x_TRACEOWNER"
    }), 404

@app.errorhandler(404)
def not_found(error):
    return jsonify({
        "status": False,
        "message": "Phone number not found",
        "developer": "@x_TRACEOWNER",
        "credit": "@x_TRACEOWNER"
    }), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({
        "status": False,
        "message": "Phone number not found",
        "developer": "@x_TRACEOWNER",
        "credit": "@x_TRACEOWNER"
    }), 404

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))