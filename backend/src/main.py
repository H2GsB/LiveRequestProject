from flask import Flask, send_from_directory

app = Flask(__name__, static_folder='static', static_url_path='/static')

@app.route('/')
def serve_index():
    # Serve o index.html do frontend
    return send_from_directory(app.static_folder, 'index.html')

@app.route('/<path:path>')
def serve_static(path):
    # Serve outros arquivos estáticos (CSS, JS, etc.)
    return send_from_directory(app.static_folder, path)

# Rotas da API (aqui você adicionaria suas rotas de song e request)
@app.route('/api/status')
def api_status():
    return {"status": "ok", "message": "Backend is running!"}

if __name__ == '__main__':
    # Usado apenas para testes locais
    app.run(debug=True, port=5000)
