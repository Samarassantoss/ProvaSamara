cat << 'EOF' > app.py
from flask import Flask
import os

app = Flask(__name__)

@app.route('/')
def home():
    itens = os.listdir('.')
    lista_html = "".join([f"<li>{item}</li>" for item in itens])
    return f"<h1>Servidor Ativo!</h1><ul>{lista_html}</ul>"

if __name__ == '__main__':
    print("--- INICIANDO SERVIDOR ---")
    app.run(host='127.0.0.1', port=5000, debug=True)
EOF