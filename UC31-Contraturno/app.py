from flask import Flask

app = Flask(__name__)

@app.route('/')
def index():
    return 'Olá Mundo!'

if __name__ == '__main__':
    app.run()

    from flask import Flask, session, render_template_string, redirect, url_for

app = Flask(__name__)
app.secret_key = 'minha_chave_secreta'

@app.route('/contador')
def contador():
    acessos = session.get('contador', 0) + 1
    session['contador'] = acessos

    return render_template_string
    

@app.route('/zerar', methods=['POST'])
def zerar_contador():
    session.pop('contador', None)  # Remove apenas o contador
    return redirect(url_for('contador'))

if __name__ == '__main__':
    app.run(debug=True)