import random
from flask import Flask, jsonify, render_template, request

app = Flask(__name__)


@app.route('/')
def index():
  return render_template('index.html')


@app.route('/gerar', methods=['POST'])
def gerar_jogos():
  dados = request.get_json()

  try:
    qtd_jogos = int(dados.get('qtd_jogos', 1))
    qtd_dezenas = int(dados.get('qtd_dezenas', 6))
  except (ValueError, TypeError):
    return (
        jsonify({'erro': 'Por favor, insira valores numéricos válidos.'}),
        400,
    )

  if qtd_dezenas < 6 or qtd_dezenas > 20:
    return (
        jsonify(
            {'erro': 'A quantidade de dezenas deve ser entre 6 (mínimo) e 20.'}
        ),
        400,
    )

  if qtd_jogos < 1 or qtd_jogos > 50:
    return (
        jsonify({'erro': 'Escolha entre 1 e 50 jogos por vez.'}),
        400,
    )

  jogos_gerados = []
  for _ in range(qtd_jogos):
    dezenas = sorted(random.sample(range(1, 61), qtd_dezenas))
    dezenas_formatadas = [f'{d:02d}' for d in dezenas]
    jogos_gerados.append(dezenas_formatadas)

  return jsonify({'jogos': jogos_gerados})


if __name__ == '__main__':
  app.run(debug=True, host='0.0.0.0', port=5000)
