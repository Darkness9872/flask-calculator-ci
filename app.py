from flask import Flask, request

app = Flask(__name__)

# Простой калькулятор
@app.route('/calc/add', methods=['GET'])
def add():
    try:
        a = float(request.args.get('a', 0))
        b = float(request.args.get('b', 0))
        result = a + b
        return f'Result: {result}'
    except ValueError:
        return 'Error: a and b must be numbers'

@app.route('/calc/multiply', methods=['GET'])
def multiply():
    try:
        a = float(request.args.get('a', 0))
        b = float(request.args.get('b', 0))
        result = a * b
        return f'Result: {result}'
    except ValueError:
        return 'Error: a and b must be numbers'

# Главная с формой (опционально)
@app.route('/')
def home():
    return '''
    <h2>Simple Calculator</h2>
    <p>Try:</p>
    <ul>
        <li><a href="/calc/add?a=5&b=3">/calc/add?a=5&b=3</a></li>
        <li><a href="/calc/multiply?a=4&b=2">/calc/multiply?a=4&b=2</a></li>
    </ul>
    '''