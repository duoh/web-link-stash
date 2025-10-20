import os
import flask
from google.cloud import firestore
import google_auth_oauthlib.flow
from werkzeug.utils import redirect

from services import get_link_data

app = flask.Flask(__name__)
# Read the secret key from an environment variable for better security
app.secret_key = os.environ.get('SECRET_KEY', 'default-secret-key-for-local-dev')

# --- Firestore Client ---
db = firestore.Client()

# --- OAuth 2.0 Setup ---
CLIENT_SECRETS_FILE = "client_secrets.json"
SCOPES = ['https://www.googleapis.com/auth/userinfo.email', 'https://www.googleapis.com/auth/userinfo.profile', 'openid']

flow = google_auth_oauthlib.flow.Flow.from_client_secrets_file(
    CLIENT_SECRETS_FILE, scopes=SCOPES)
# This will be updated later with our Cloud Run URL
flow.redirect_uri = os.environ.get('REDIRECT_URI', 'http://localhost:5000/callback')

# ... (the rest of your routes: @app.route('/'), @app.route('/login'), etc. are all the same)

@app.route('/')
def index():
    if 'credentials' not in flask.session:
        return flask.render_template('login.html')
    user_email = flask.session['email']
    links_ref = db.collection('users').document(user_email).collection('links')
    links = [doc.to_dict() for doc in links_ref.stream()]
    return flask.render_template('index.html', links=links)

@app.route('/login')
def login():
    authorization_url, state = flow.authorization_url(
        access_type='offline',
        include_granted_scopes='true')
    flask.session['state'] = state
    return flask.redirect(authorization_url)

@app.route('/callback')
def callback():
    # Set environment variables for local testing to relax scope validation
    os.environ['OAUTHLIB_INSECURE_TRANSPORT'] = '1'
    os.environ['OAUTHLIB_RELAX_TOKEN_SCOPE'] = '1'
    flow.fetch_token(authorization_response=flask.request.url)
    credentials = flow.credentials
    flask.session['credentials'] = credentials_to_dict(credentials)
    session = flow.authorized_session()
    user_info = session.get('https://www.googleapis.com/oauth2/v3/userinfo').json()
    flask.session['email'] = user_info['email']
    return flask.redirect('/')

@app.route('/logout')
def logout():
    flask.session.clear()
    return flask.redirect('/')

@app.route('/add_link', methods=['POST'])
def add_link():
    if 'credentials' not in flask.session:
        return flask.redirect('login')
    url = flask.request.form['url']
    user_email = flask.session['email']
    try:
        title, summary, tags = get_link_data(url)
        link_data = { 'url': url, 'title': title, 'summary': summary, 'tags': tags }
        db.collection('users').document(user_email).collection('links').add(link_data)
    except Exception as e:
        print(f"Error adding link: {e}")
        pass
    return flask.redirect('/')

def credentials_to_dict(credentials):
    return {'token': credentials.token,
            'refresh_token': credentials.refresh_token,
            'token_uri': credentials.token_uri,
            'client_id': credentials.client_id,
            'client_secret': credentials.client_secret,
            'scopes': credentials.scopes}

# The __main__ block is no longer needed as gunicorn will run the app

