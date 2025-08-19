 Este é um bot simples, mas poderoso, que eu criei para me manter atualizado com notícias de temas que me interessam, direto no Telegram. A ideia é automatizar a busca por notícias e enviá-las para um canal específico, sem complicação.

Ele usa a API do Gnews para encontrar notícias e o Telegram para postar tudo. Super fácil de configurar!

O que você precisa para rodar?
Python 3.x: A linguagem de programação do nosso projeto.

pip: O gerenciador de pacotes do Python.


2. Crie suas chaves secretas:
Para o bot funcionar, ele precisa de algumas credenciais. Calma, elas ficam seguras!

Token do seu Bot do Telegram: Fale com o @BotFather no Telegram, crie um novo bot e pegue o token que ele te der.

ID do seu Canal: Adicione seu bot como administrador do canal onde as notícias serão postadas. Depois, encaminhe uma mensagem do canal para o bot @get_id_bot pra pegar o ID do chat (ele começa com -100).

Chave da API do Gnews: Crie uma conta gratuita no Gnews e pegue sua chave.

3. Configure o arquivo .env:
No mesmo diretório do seu projeto, crie um arquivo chamado .env e coloque suas chaves nele. ATENÇÃO: Nunca compartilhe este arquivo ou poste ele no GitHub! O arquivo .gitignore já está configurado para ignorá-lo.


4. Instale as dependências:
Agora é só instalar as bibliotecas que o bot precisa.

Bash

pip install -r requirements.txt


5. E por fim, é só rodar!

Bash

python seu_script.py