import os
from flask import Flask, render_template
from flask_socketio import SocketIO, emit

app = Flask(__name__)
app.config['SECRET_KEY'] = 'santu_secret_key_123'
socketio = SocketIO(app, cors_allowed_origins="*")

@app.route('/')
def index():
    # This is the page Mita will open
    return render_template('mita.html')

@app.route('/santu')
def santu():
    # This is your private control panel
    return render_template('santu.html')

@socketio.on('audio_chunk')
def handle_audio_chunk(data):
    # Relays the audio binary data directly to Mita's page
    emit('play_audio', data, broadcast=True, include_self=False)

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    socketio.run(app, host='0.0.0.0', port=port)