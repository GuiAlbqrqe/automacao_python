# language: pt
@login
Funcionalidade: Login no Sauce Demo
    Como usuário da loja
    Quero fazer login no sistema
    Para acessar a página de produtos

    Contexto: Acessar a página de login
        Dado que o usuário esteja na página de login

    @caminho_feliz 
    Cenário: Validar se é possível fazer login com dados corretos
        Quando o login for realizado com o usuário "standard_user" e a senha "secret_sauce"
        Então a página de produtos com o titulo "Products" deve ser acessada

    @caminho_feliz
    Cenário: Validar se o usuario problem_user consegue fazer login
        Quando o login for realizado com o usuário "problem_user" e a senha "secret_sauce"
        Então a página de produtos com o titulo "Products" deve ser acessada

    @fluxo_alternativo
    Esquema do Cenario: Login inválido com vários usuários
        Quando o login for realizado com o usuário "<usuario>" e a senha "<senha>"
        Então a mensagem de erro "<mensagem>" deve aparecer

        Exemplos:
            |usuario         |senha             |mensagem                                                                  |
            |standard_user   |erro_senha_Errada |Epic sadface: Username and password do not match any user in this service |
            |locked_out_user |secret_sauce      |Epic sadface: Sorry, this user has been locked out.                       |

        
        