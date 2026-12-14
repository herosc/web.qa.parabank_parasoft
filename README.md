**🇧🇷 Português** | [🇺🇸 English](README.en.md)

# ParaBank — Automação de Testes Web

Projeto de automação de testes web baseado em *BDD* para a [ParaBank](https://parabank.parasoft.com/parabank/index.htm), desenvolvido com *Python*, *Behave* e *Selenium WebDriver*.

A ideia do projeto é cobrir cenários positivos e negativos de cadastro de usuários, autenticação e transferência de fundos, com foco em especificações claras, código de automação reutilizável e cenários de teste independentes.

## Importante - do ambiente

O projeto funciona normalmente pela aplicação WEB da ParaBank (ParaSoft). Porém, este ambiente tem *limitações* que comprometem o funcionamento do projeto. Por se tratar de uma base *pública* de dados, ela é limpa *de forma regular*, se fazendo necessária a criação dos dados que serão utilizados nos testes todas as vezes. *Isso compromete a executabilidade deste projeto de automação de testes.* Por isso, como solução técnica, recomendo que rode o projeto utilizando o docker com ambiente local, crie os dados necessários para os testes (apenas uma vez, já que estamos rodando localmente) e poderá executar todos os testes sem problemas:

| Dado | Login | Transferência |
| --- | --- | --- |
| Username | h.ct01.topaz | cth03.topaz |
| Password | 123456 | 123456 |
| First Name | Topaz | Livre |
| Last Name | Login Success | Livre |
| Contas necessárias | Uma | Duas |
| Account IDs | Consultar após cadastro | Consultar após criação |

## Status do projeto

A infraestrutura de automação e os cenários funcionais previstos no desafio técnico foram implementados.

O projeto contempla sete cenários automatizados, incluindo fluxos positivos e negativos de registro de usuários, autenticação e transferência de fundos.

A execução é suportada tanto no ambiente público do ParaBank quanto em uma instância local via Docker.

A preparação automatizada de massa de testes via API permanece como uma oportunidade de evolução do projeto.

## Tecnologias utilizadas

| Tecnologia | Finalidade |
| --- | --- |
| Python 3.13.x | Linguagem de programação |
| Behave 1.3.3 | Framework BDD e executor de testes |
| Gherkin | Especificação de comportamentos |
| Selenium WebDriver | Automação do navegador |
| Google Chrome | Navegador suportado |
| Git | Controle de versão |

As versões das dependências estão fixadas no `requirements.txt` para garantir a reprodutibilidade do ambiente. O Python 3.13 foi escolhido como uma base conservadora de compatibilidade para a stack de automação, em vez de exigir a versão mais recente do Python.

## Configuração do ambiente

### Pré-requisitos

- [Python 3.13.x](https://www.python.org/downloads/), com pip e venv disponíveis.
- [Google Chrome](https://www.google.com/chrome/) instalado localmente.
- [Git](https://git-scm.com/downloads), caso o repositório seja clonado.
- [Docker Desktop com Docker Compose](https://docs.docker.com/desktop/setup/install/windows-install/) (opcional, para execução local do ParaBank)
- Acesso à internet para instalar as dependências, acessar o ParaBank e permitir que o Selenium Manager obtenha um driver compatível, quando necessário.

### 1. Obter o repositório

Clone este repositório utilizando sua URL Git (substitua `YOUR_REPOSITORY_URL` pela URL real):

```bash
git clone YOUR_REPOSITORY_URL web.qa.parabank_parasoft
cd web.qa.parabank_parasoft
```

Como alternativa, extraia o arquivo ZIP do repositório e abra um terminal na raiz do projeto extraído. Todos os comandos seguintes devem ser executados a partir desse diretório.

### 2. Criar e ativar um ambiente virtual

**Windows — Git Bash**

```bash
py -3.13 -m venv .venv
source .venv/Scripts/activate
```

**Windows — PowerShell**

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**Linux / macOS — Bash ou Zsh** (requer o Python 3.13 instalado)

```bash
python3.13 -m venv .venv
source .venv/bin/activate
```

Confirme se o interpretador ativo pertence ao ambiente virtual:

```bash
python --version
python -c "import sys; print(sys.executable)"
```

A versão deve ser Python 3.13.x e o executável deve estar localizado dentro de `.venv`.

### 3. Instalar e verificar as dependências

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m pip check
python -m behave --version
```

A versão esperada do Behave é `1.3.3`. O ambiente virtual não é versionado e deve ser criado separadamente em cada máquina.

### 4. Verificar a inicialização do navegador

```bash
python -c "from selenium import webdriver; driver = webdriver.Chrome(); driver.quit()"
```

O Chrome deve abrir e fechar sem erros.

### 5. Execução local e Docker

Instale o Docker seguindo a documentação oficial.
Depois, inicialize o Docker:

```bash
docker --version
docker compose version
docker info
```

O arquivo `compose.yaml` está disponível na raiz do projeto com todas as configurações necessárias.
Execute:

```bash
docker compose up -d
```

Na primeira vez, a imagem do ParaBank será baixada *automaticamente*.
Para verificar o status do containter:

```bash
docker compose ps
```

Após a inicialização da aplicação, o ParaBank estará disponível no seguinte endereço:

`http://localhost:8080/parabank/index.htm`

*Não é necessário clonar ou compilar o código-fonte do ParaBank*.

## Execução dos testes

Os comandos devem ser executados na raiz do projeto, com o ambiente virtual (`.venv`) ativo e as dependências instaladas.

Para que os testes gerem um relatório de evidência, rode:

```bash
python -m behave -D env=local -D headless=true -f modern-html -o evidence/regression.html
```

### Seleção do ambiente

Crie o arquivo `.env` a partir do `.env.example`:

```bash
cp .env.example .env
```

Configure suas preferências de execução:

```dotenv
TEST_ENV=local
HEADLESS=true
```

Caso o `.env` não seja configurado, será utilizado o ambiente público com o navegador visível.

| Ambiente | Comando |
| --- | --- |
| Padrão | `python -m behave` |
| Público | `python -m behave -D env=public` |
| Local (Docker) | `python -m behave -D env=local` |

Para executar localmente, o Docker deve estar em execução e a aplicação inicializada com `docker compose up -d`.

### Execução por funcionalidade ou classificação

| Escopo | Comando |
| --- | --- |
| Regressão completa | `python -m behave` |
| Login | `python -m behave --tags="@login"` |
| Registro | `python -m behave --tags="@registration"` |
| Transferência | `python -m behave --tags="@transfer"` |
| Testes positivos | `python -m behave --tags="@positive"` |
| Testes negativos | `python -m behave --tags="@negative"` |
| Smoke Tests | `python -m behave --tags="@smoke"` |
| Cenário específico | `python -m behave --name="Successful login"` |
| Validação dos Steps | `python -m behave --dry-run` |

### Parâmetros de execução

As configurações do framework estão centralizadas no `behave.ini`, enquanto o `.env` define as preferências individuais de execução.

Os parâmetros podem ser sobrescritos pela linha de comando:

| Parâmetro | Valores | Finalidade |
| --- | --- | --- |
| `env` | `local`, `public` | Seleção do ambiente |
| `headless` | `true`, `false` | Visibilidade do navegador |
| `timeout` | Segundos (padrão: 10) | Tempo das esperas explícitas |
| `browser` | `chrome` | Seleção do navegador |

### Combinando parâmetros

**Testes negativos de Login:**

```bash
python -m behave --tags="@login and @negative"
```

**Transferência no ambiente local:**

```bash
python -m behave --tags="@transfer" -D env=local
```

**Regressão local em modo headless:**

```bash
python -m behave -D env=local -D headless=true
```

> Os ambientes local e público possuem bancos de dados independentes. Certifique-se de que a massa de testes necessária esteja disponível no ambiente selecionado.

## Arquitetura

O projeto adota uma variação em camadas do Page Object Model (POM), denominada **Layered Page Object Model**. O Behave fornece a camada de execução BDD, enquanto os Page Objects encapsulam os detalhes da automação do navegador.

Em vez de concentrar localizadores, interações com componentes, fluxos de ações e consultas de estado em uma única classe Page Object, essas responsabilidades são distribuídas entre módulos específicos. Trata-se de uma decisão arquitetural, não de uma exigência do Behave ou de uma implementação formal do Screenplay Pattern.

### Estrutura de diretórios

A estrutura a seguir é a planejada para o projeto. Os módulos são adicionados de forma incremental, conforme se tornam necessários.

```text
web.qa.parabank_parasoft/
├── core/
│   ├── base_page.py
│   └── driver_factory.py
├── data/
│   ├── global_data.py
│   ├── login/
│   │   └── login_data.py
│   ├── register/
│   │   └── register_data.py
│   └── transfer/
│       └── transfer_data.py
├── features/
│   ├── login/
│   │   └── login.feature
│   ├── register/
│   │   └── register.feature
│   ├── transfer/
│   │   └── transfer.feature
│   ├── steps/
│   │   ├── login_steps.py
│   │   ├── register_steps.py
│   │   └── transfer_steps.py
│   └── environment.py
├── pages/
│   ├── login_page/
│   │   ├── elements.py
│   │   ├── interactions.py
│   │   ├── actions.py
│   │   └── questions.py
│   ├── register_page/
│   ├── accounts_page/
│   └── transfer_page/
├── evidence/
├── .gitignore
├── behave.ini
├── requirements.txt
├── README.md
└── README.en.md
```

### Responsabilidades

| Camada | Responsabilidade |
| --- | --- |
| Features | Descrever comportamentos de negócio observáveis em Gherkin, sem detalhes de implementação do Selenium. |
| Step Definitions | Associar o Gherkin ao Python, preparar os dados do cenário, invocar operações e validar os resultados esperados. |
| Elements | Centralizar os localizadores de elementos, sem armazenar instâncias de `WebElement` em cache. |
| Interactions | Encapsular operações sobre componentes específicos, utilizando métodos genéricos do Core quando apropriado. |
| Actions | Compor interações em operações reutilizáveis no nível da página, como submeter um formulário de login. |
| Questions | Consultar o estado da aplicação e retornar valores para as assertions nos Step Definitions. |
| Data | Fornecer massa de testes estática e gerada dinamicamente, separada das configurações de execução. |
| Core | Fornecer a criação do WebDriver, navegação, esperas explícitas e operações genéricas do navegador. |
| Environment | Gerenciar os hooks do Behave, o contexto dos cenários e o ciclo de vida do navegador. |

### Fluxo de execução

As Actions compõem interações específicas da página. Tanto Interactions quanto Questions utilizam Elements para obter localizadores e Core para realizar operações genéricas do navegador. Elements fornece as definições dos localizadores, mas não executa comandos no navegador.

A utilização prevista é que um step de login invoque uma Action parametrizada, responsável por preencher o nome de usuário e a senha e submeter o formulário. Um step posterior consulta o estado resultante da aplicação e valida o comportamento esperado. A mesma Action pode atender a cenários de login válido e inválido sem duplicar a sequência de interações.

## Relatórios e evidências

O Behave pode gerar relatórios JUnit XML utilizando seu recurso nativo de geração de relatórios:

```bash
python -m behave --junit --junit-directory reports
```

Os artefatos temporários de execução em `reports/`, `screenshots/` e `logs/` são excluídos do controle de versão. Evidências selecionadas de execução serão adicionadas a `evidence/` para a entrega final. A captura automatizada de screenshots e as evidências finais de execução ainda não foram implementadas.

## Referências

- [Documentação do Python](https://docs.python.org/3.13/)
- [Documentação do Behave](https://behave.readthedocs.io/en/stable/)
- [Documentação do Selenium WebDriver](https://www.selenium.dev/documentation/webdriver/)
- [Selenium — Page Object Models](https://www.selenium.dev/documentation/test_practices/encouraged/page_object_models/)
- [ParaBank](https://parabank.parasoft.com/parabank/index.htm)
