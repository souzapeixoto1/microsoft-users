from flask import Flask, render_template, request, session, send_file
from ad_utils import get_inactive_users_mock as get_inactive_users
import os
import pandas as pd
from io import BytesIO

app = Flask(__name__)
# É importante definir uma chave secreta para usar sessões no Flask
app.secret_key = os.urandom(24)

@app.route('/')
def index():
    # Limpa dados da sessão antiga ao carregar a página inicial
    session.pop('users_data', None)
    return render_template('index.html')

@app.route('/buscar', methods=['POST'])
def buscar_usuarios():
    try:
        # No futuro, podemos trocar para a função real get_ad_users_real
        users = get_inactive_users()
        # Armazena os resultados na sessão para uso posterior (ex: exportação)
        session['users_data'] = users
        return render_template('index.html', users=users)
    except Exception as e:
        # Tratamento de erro genérico
        error_message = f"Ocorreu um erro ao buscar os usuários: {e}"
        return render_template('index.html', error=error_message)

@app.route('/exportar', methods=['POST'])
def exportar_excel():
    users = session.get('users_data', None)
    if not users:
        return "Nenhum dado para exportar. Por favor, realize a busca primeiro.", 400

    try:
        # Converte a lista de dicionários em um DataFrame do Pandas
        df = pd.DataFrame(users)

        # Cria um buffer de bytes em memória para salvar o arquivo Excel
        output = BytesIO()
        with pd.ExcelWriter(output, engine='openpyxl') as writer:
            df.to_excel(writer, index=False, sheet_name='Usuários Inativos')

        # Retorna o ponteiro do buffer para o início
        output.seek(0)

        # Envia o arquivo para o usuário
        return send_file(
            output,
            mimetype='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
            as_attachment=True,
            download_name='usuarios_inativos.xlsx'
        )
    except Exception as e:
        return f"Ocorreu um erro ao gerar o arquivo Excel: {e}", 500

@app.route('/cafe')
def cafe_page():
    menu_items = [
        {
            "id": 1,
            "name": "Café Expresso",
            "description": "Um café forte e encorpado para começar o dia.",
            "price": 5.00,
            "category": "drinks"
        },
        {
            "id": 2,
            "name": "Cappuccino",
            "description": "Expresso com leite vaporizado e espuma cremosa.",
            "price": 8.50,
            "category": "drinks"
        },
        {
            "id": 3,
            "name": "Latte",
            "description": "Café suave com bastante leite.",
            "price": 9.00,
            "category": "drinks"
        },
        {
            "id": 4,
            "name": "Pão de Queijo",
            "description": "Tradicional pão de queijo mineiro, quentinho.",
            "price": 4.50,
            "category": "food"
        },
        {
            "id": 5,
            "name": "Bolo de Cenoura",
            "description": "Fatia generosa com cobertura de chocolate.",
            "price": 12.00,
            "category": "food"
        },
        {
            "id": 6,
            "name": "Sanduíche Natural",
            "description": "Pão integral, frango, alface e tomate.",
            "price": 15.00,
            "category": "food"
        },
        {
            "id": 7,
            "name": "Chá Gelado",
            "description": "Refrescante chá de pêssego com limão.",
            "price": 7.00,
            "category": "drinks"
        },
         {
            "id": 8,
            "name": "Croissant",
            "description": "Massa folhada amanteigada.",
            "price": 10.00,
            "category": "food"
        }
    ]
    return render_template('cafe.html', menu_items=menu_items)

if __name__ == '__main__':
    app.run(debug=True)
