# Verificador de Usuários Inativos do Active Directory

Esta é uma aplicação web simples para identificar e exportar uma lista de usuários no Active Directory (AD) que não fazem login há mais de um ano.

## Funcionalidades

- Interface web amigável.
- Busca de usuários inativos (último login há mais de 365 dias).
- Exportação da lista de usuários para um arquivo Excel (`.xlsx`).

## Pré-requisitos

- Python 3.6 ou superior
- `pip` (gerenciador de pacotes do Python)
- Acesso a um ambiente com Active Directory (para a funcionalidade real)

## Instalação

1.  **Clone ou baixe este projeto:**
    ```bash
    git clone <url-do-repositorio>
    cd <pasta-do-projeto>
    ```

2.  **Crie um ambiente virtual (recomendado):**
    ```bash
    python -m venv venv
    source venv/bin/activate  # No Windows, use `venv\Scripts\activate`
    ```

3.  **Instale as dependências:**
    O projeto vem com uma função de exemplo que não precisa de conexão real com o AD. Para instalar as bibliotecas básicas, execute:
    ```bash
    pip install -r requirements.txt
    ```

## Como Usar

1.  **Execute a aplicação:**
    ```bash
    python app.py
    ```

2.  **Acesse no navegador:**
    Abra seu navegador e acesse o endereço: `http://127.0.0.1:5000`

3.  **Busque os usuários:**
    Clique no botão "Buscar Usuários Inativos". A aplicação usará os dados de exemplo para exibir uma lista.

4.  **Exporte para Excel:**
    Após a busca, clique no botão "Exportar para Excel" para baixar o arquivo `.xlsx`.

## Conectando ao seu Active Directory Real

Para que a aplicação consulte o seu AD de verdade, siga os passos abaixo.

**Passo 1: Instalar a biblioteca `pyad`**

A biblioteca `pyad` é necessária para a comunicação com o AD. Ela funciona apenas em sistemas Windows que já fazem parte de um domínio.

-   Abra o arquivo `requirements.txt`.
-   Descomente a linha `# pyad` (remova o `#`).
-   Instale a biblioteca:
    ```bash
    pip install -r requirements.txt
    ```

**Passo 2: Alterar o código para usar a função real**

-   Abra o arquivo `app.py`.
-   Encontre a linha que importa a função de busca:
    ```python
    from ad_utils import get_inactive_users_mock as get_inactive_users
    ```
-   Altere-a para importar a função `get_ad_users_real` do `ad_utils.py`:
    ```python
    from ad_utils import get_ad_users_real as get_inactive_users
    ```
-   **Importante:** A função `get_ad_users_real` em `ad_utils.py` está pronta, mas pode precisar de ajustes dependendo da configuração do seu domínio. Talvez seja necessário especificar um `domain_controller` ou credenciais se o computador que executa o script não tiver as permissões necessárias.

Após essas alterações, reinicie a aplicação (`python app.py`) e ela estará pronta para consultar seu ambiente de produção.
