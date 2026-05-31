from flask import Flask, render_template, jsonify

app = Flask(__name__)

# --- STEP 6: Simulated NoSQL/JSON Database Records ---
# Think of this dict as a collection of documents inside a database like Firebase
mock_database = {
    "1": {
        "target_ip": "10.10.10.14",
        "hostname": "legacy.htb",
        "os_match": "Windows XP SP3",
        "vulnerability": "MS08-067 (NetAPI Remote Code Execution)",
        "risk_level": "CRITICAL"
    },
    "2": {
        "target_ip": "10.10.10.3",
        "hostname": "lamela.htb",
        "os_match": "Ubuntu Linux",
        "vulnerability": "Samba 3.0.20 (Remote Command Execution)",
        "risk_level": "HIGH"
    },
    "3": {
        "target_ip": "192.168.1.105",
        "hostname": "internal-nas",
        "os_match": "Embedded FreeNAS",
        "vulnerability": "<img src=x onerror=alert('SentinAI_Hacked_via_XSS')>",
        "risk_level": "LOW"
    }
}

# Serve our main UI control dashboard
@app.route('/')
def index():
    return render_template('index.html')


# --- STEP 7: The Vulnerability Data Query API Endpoint ---
@app.route('/api/v1/vuln/<user_id>', methods=['GET'])
def get_vulnerability_data(user_id):
    # Query the database for the requested ID record
    record = mock_database.get(str(user_id))
    
    if record:
        # Return the database record back to the client as an actual JSON response object
        return jsonify(record)
    else:
        # Return a standardized 404 resource error object if the document target doesn't exist
        return jsonify({"error": "Target target profile record not found inside database."}), 404


if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000, debug=True)
