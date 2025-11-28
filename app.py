from flask import Flask, render_template, request, jsonify, send_file
import socket
import csv
from datetime import datetime
import os

app = Flask(__name__, 
           template_folder='fitness-club-website/templates',
           static_folder='fitness-club-website/static')

# Ensure data directory exists
data_dir = 'fitness-club-website/data'
if not os.path.exists(data_dir):
    os.makedirs(data_dir)

CSV_FILE = os.path.join(data_dir, 'contacts.csv')
TXT_FILE = os.path.join(data_dir, 'contacts.txt')

def init_csv():
    """Create CSV file with headers if it doesn't exist"""
    if not os.path.exists(CSV_FILE):
        with open(CSV_FILE, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(['Timestamp', 'Name', 'Email', 'Message'])

def get_ip_address():
    try:
        # Get the local IP address
        hostname = socket.gethostname()
        ip_address = socket.gethostbyname(hostname)
        return ip_address
    except:
        return "localhost"

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/services')
def services():
    return render_template('services.html')

@app.route('/testimonials')
def testimonials():
    return render_template('testimonials.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/admin')
def admin():
    """Admin page to view contacts"""
    contacts_content = "No contact submissions yet."
    try:
        if os.path.exists(TXT_FILE):
            with open(TXT_FILE, 'r', encoding='utf-8') as f:
                contacts_content = f.read()
    except Exception as e:
        contacts_content = f"Error reading contacts: {e}"
    
    return f'''
    <!DOCTYPE html>
    <html>
    <head>
        <title>Admin - Contacts</title>
        <style>
            body {{ font-family: Arial, sans-serif; margin: 40px; }}
            h1 {{ color: #333; }}
            pre {{ background: #f5f5f5; padding: 20px; border-radius: 5px; }}
            .nav {{ margin-bottom: 20px; }}
            .nav a {{ margin-right: 15px; text-decoration: none; color: #667eea; }}
        </style>
    </head>
    <body>
        <div class="nav">
            <a href="/">← Back to Website</a>
            <a href="/view_contacts_txt">Download Text File</a>
            <a href="/view_contacts_csv">Download CSV File</a>
        </div>
        <h1>Contact Form Submissions</h1>
        <pre>{contacts_content}</pre>
    </body>
    </html>
    '''

@app.route('/view_contacts_txt')
def view_contacts_txt():
    """View the text file directly"""
    if os.path.exists(TXT_FILE):
        return send_file(TXT_FILE, as_attachment=True)
    return "No contacts file found"

@app.route('/view_contacts_csv')
def view_contacts_csv():
    """View the CSV file directly"""
    if os.path.exists(CSV_FILE):
        return send_file(CSV_FILE, as_attachment=True)
    return "No CSV file found"

@app.route('/submit_contact', methods=['POST'])
def submit_contact():
    try:
        data = request.get_json()
        name = data.get('name')
        email = data.get('email')
        message = data.get('message')
        
        if not name or not email or not message:
            return jsonify({
                'success': False,
                'message': 'All fields are required.'
            }), 400
        
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        # Save to text file
        contact_data = f"Time: {timestamp}\nName: {name}\nEmail: {email}\nMessage: {message}\n{'-'*50}\n"
        with open(TXT_FILE, 'a', encoding='utf-8') as f:
            f.write(contact_data)
        
        # Save to CSV file
        init_csv()
        with open(CSV_FILE, 'a', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow([timestamp, name, email, message])
        
        print(f"✅ New contact: {name} ({email})")
        print("📁 Data saved to both text and CSV files")
        
        return jsonify({
            'success': True,
            'message': 'Thank you for your message! We will get back to you soon.'
        })
    except Exception as e:
        print(f"❌ Error: {e}")
        return jsonify({
            'success': False,
            'message': 'An error occurred. Please try again.'
        }), 500

if __name__ == '__main__':
    ip = get_ip_address()
    print("🚀 Fitness Club Website Started!")
    print("📧 Contact form data will be saved to:")
    print(f"   - {TXT_FILE}")
    print(f"   - {CSV_FILE}")
    print(f"👨💼 Admin page: http://localhost:5000/admin")
    print(f"Website is running at:")
    print(f"Local: http://localhost:5000")
    print(f"Network: http://{ip}:5000")
    print("Press Ctrl+C to stop the server")
    app.run(debug=True, host='0.0.0.0', port=5000)
