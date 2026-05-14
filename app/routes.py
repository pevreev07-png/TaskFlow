from app import app

@app.route('/')
def index():
    return 'TaskFlow is running!'
