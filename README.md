Esse bot simples e eficiente é a sua ferramenta para se manter atualizado com as notícias de geopolítica, perfeito para a produção de conteúdo do seu canal no YouTube. Ele automatiza a busca por notícias e as envia diretamente para um canal específico no Telegram, sem complicação.

Ele usa a API do Gnews para encontrar as notícias mais recentes e o Telegram para postar tudo. A configuração é rápida e fácil!

O que você precisa para rodar
Python 3.x: A linguagem de programação do nosso projeto.

pip: O gerenciador de pacotes do Python.

Passo a passo para configurar e rodar
1. Crie suas chaves secretas
Para o bot funcionar, ele precisa de algumas credenciais. Elas ficam seguras e não devem ser compartilhadas.

Token do seu Bot do Telegram: Fale com o @BotFather no Telegram, crie um novo bot e pegue o token que ele te der.

ID do seu Canal: Adicione seu bot como administrador do canal onde as notícias serão postadas. Depois, encaminhe uma mensagem do canal para o bot @get_id_bot para pegar o ID do chat (ele começa com -100).

Chave da API do Gnews: Crie uma conta gratuita no Gnews e pegue sua chave.

2. Configure o arquivo .env
No mesmo diretório do seu projeto, crie um arquivo chamado .env e coloque suas chaves nele.

ATENÇÃO: Nunca compartilhe este arquivo ou poste ele no GitHub! O arquivo .gitignore já está configurado para ignorá-lo.

3. Instale as dependências
Agora é só instalar as bibliotecas que o bot precisa.

Bash

pip install -r requirements.txt
4. E por fim, é só rodar!
Bash

python seu_script.py
