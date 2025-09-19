# Módulo para funções de Active Directory
import pandas as pd
from datetime import datetime, timedelta

def get_inactive_users_mock():
    """
    Gera uma lista de dicionários de usuários inativos para fins de teste.
    Em um ambiente de produção, esta função seria substituída por uma consulta
    real ao Active Directory.
    """
    print("Atenção: Usando dados de exemplo (mock).")
    # Data de um ano atrás
    one_year_ago = datetime.now() - timedelta(days=365)

    # Gerando dados de exemplo
    users_data = [
        {
            "Nome de Usuário": "joao.silva",
            "Nome Completo": "João da Silva",
            "Email": "joao.silva@example.com",
            "Último Logon": (one_year_ago - timedelta(days=30)).strftime('%Y-%m-%d %H:%M:%S'),
            "Descrição": "Conta de teste 1"
        },
        {
            "Nome de Usuário": "maria.santos",
            "Nome Completo": "Maria dos Santos",
            "Email": "maria.santos@example.com",
            "Último Logon": (one_year_ago - timedelta(days=120)).strftime('%Y-%m-%d %H:%M:%S'),
            "Descrição": "Conta de teste 2"
        },
        {
            "Nome de Usuário": "pedro.almeida",
            "Nome Completo": "Pedro Almeida",
            "Email": "pedro.almeida@example.com",
            "Último Logon": (datetime.now() - timedelta(days=10)).strftime('%Y-%m-%d %H:%M:%S'), # Usuário Ativo
            "Descrição": "Conta de teste 3"
        },
        {
            "Nome de Usuário": "ana.oliveira",
            "Nome Completo": "Ana Oliveira",
            "Email": "ana.oliveira@example.com",
            "Último Logon": (one_year_ago - timedelta(days=400)).strftime('%Y-%m-%d %H:%M:%S'),
            "Descrição": "Conta de teste 4"
        }
    ]

    # Filtrando usuários inativos (último logon > 1 ano)
    inactive_users = [
        user for user in users_data
        if datetime.strptime(user["Último Logon"], '%Y-%m-%d %H:%M:%S') < one_year_ago
    ]

    return inactive_users

def get_ad_users_real():
    """
    Esta é a função que se conectará ao AD real.
    Requer a biblioteca pyad e configuração adequada.
    """
    # Este código está comentado porque requer um ambiente AD real.
    # from pyad import aduser
    # from datetime import datetime, timedelta

    # # Define o limite de tempo para inatividade (365 dias)
    # time_limit = datetime.now() - timedelta(days=365)

    # try:
    #     # Busca todos os usuários no AD. Pode ser necessário ajustar o filtro.
    #     all_users = aduser.ADUser.get_all()

    #     inactive_users_list = []
    #     for user in all_users:
    #         # O atributo lastLogonTimestamp pode ser None se o usuário nunca logou
    #         last_logon_native = user.get_attribute('lastLogonTimestamp', False)

    #         if last_logon_native:
    #             # Conversão do formato de timestamp do AD para datetime
    #             # O timestamp é o número de intervalos de 100 nanossegundos desde 1 de janeiro de 1601
    #             last_logon_date = datetime(1601, 1, 1) + timedelta(microseconds=last_logon_native / 10)

    #             if last_logon_date < time_limit:
    #                 user_info = {
    #                     "Nome de Usuário": user.get_attribute('sAMAccountName', False),
    #                     "Nome Completo": user.get_attribute('displayName', False),
    #                     "Email": user.get_attribute('mail', False),
    #                     "Último Logon": last_logon_date.strftime('%Y-%m-%d %H:%M:%S'),
    #                     "Descrição": user.get_attribute('description', False)
    #                 }
    #                 inactive_users_list.append(user_info)

    #     return inactive_users_list

    # except Exception as e:
    #     print(f"Erro ao conectar ao Active Directory: {e}")
    #     return []

    # Por enquanto, retornamos os dados mockados
    return get_inactive_users_mock()
