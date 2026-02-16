# streamlit-login-auth

Este app mostra uma maneira de autenticar uma aplicação em Streamlit. É modular para que possa facilmente ser adaptada e ser utilizada como ponto de partida para outros projetos.

## Estrutura

app/
│
├── main.py     # Página principal
├── login.py    # Formulário de login
├── auth.py     # Função de autenticação
└── utils.py    # Funções diversas

1. Módulos principais

### main.py

- É a tela principal do sistema.
- Chama o SplashScreen na primeira vez que é executada.
- Chama a tela de login, e só visualizada após a autenticação do usuário.
- Apresenta o menu lateral, com chamadas para as demais aplicações, botão de logout e visualização das informações do sistema (ex: versão, data de atualização, módulos e suas versões).

### login.py

- Abre o formulário para entrada do usuário e senha.
- Chama a função de autenticação. 
- Quando autenticado, reinicia a aplicação para mostrar a página principal.

### auth.py
- Executa todas as validações necessárias para autenticação do usuário.
- Por enquanto, valida apenas *hardcoded* usuário ```admin``` e senha ```1234```.
- Ainda iremos implementar as autenticações LDAP e em banco de dados, e controle de sessão usando JWT .

2. Outros 

### utils.py
- ```get_modules_info(all: bool = False)``` 
  - retorna ```dict``` contendo os móduloes e suas versões.
  - se all=False, retorna apenas os módulos deste aplicativo. 
  - se all=True, retorna todos os módulos carregados.
- ```get_release_info(section: str = None)``` -> 
  - retorna ```dict``` contendo as entradas do arquivo ```releases.toml```.
  - se ```section``` for especificada, retorna somente estradas daquela seção.
  - caso contrário, retorna todas as estradas, respeitando o aninhamento das entradas.

### release.toml
- arquivo com as informações da versão do aplicativo.
- deve seguir a formatação:
```toml
# DISPLAY
APPNAME = Nome do app a ser mostrado nas telas

# DEPLOY
VERSION = Número da versão (formato Semantic Versioning)
RELEASE = Data de liberação da versão (formato YYYY-MM-DD)
DOC = Identificação da documentação técnica das alterações
```

-----


TODO:
- implementar autenticação LDAP
- implementar persistência da seção por cookies
- util.get_release_info() -> passar lista de seções como parâmetro
- implementar log error/warn/info (console e arquivo)
- implementar modulo de configuracao (ler .toml, visualizar logs)

