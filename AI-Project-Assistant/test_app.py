"""
Simple Flask test - to verify Flask works
"""
from flask import Flask

app = Flask(__name__)

@app.route('/')
def hello():
    return '''
    <html>
        <body style="text-align: center; padding: 50px;">
            <h1>Flask is working!</h1>
            <p>If you see this, Flask is running correctly.</p>
            <p><a href="/app">Go to AI Project Assistant</a></p>
        </body>
    </html>
    '''

@app.route('/app')
def main_app():
    return '''
    <html>
        <head>
            <title>AI Project Design Assistant</title>
            <style>
                body { font-family: Arial; text-align: center; padding: 50px; background: #667eea; color: white; }
                .container { background: white; color: #333; padding: 30px; border-radius: 10px; max-width: 600px; margin: 0 auto; }
                h1 { color: #667eea; }
                input { padding: 10px; width: 100%; font-size: 16px; }
                button { padding: 10px 20px; background: #667eea; color: white; border: none; cursor: pointer; font-size: 16px; }
            </style>
        </head>
        <body>
            <div class="container">
                <h1>AI Project Design Assistant</h1>
                <p>Test Page - Flask is running!</p>
                <input type="text" placeholder="Enter project name..." id="projectInput">
                <button onclick="alert('API test - click Analyze')">Analyze Project</button>
            </div>
        </body>
    </html>
    '''

if __name__ == '__main__':
    print("=" * 60)
    print("Flask Test Server")
    print("=" * 60)
    print("\nOpen your browser:")
    print("http://127.0.0.1:5000")
    print("\n" + "=" * 60)
    app.run(debug=True, host='127.0.0.1', port=5000)
