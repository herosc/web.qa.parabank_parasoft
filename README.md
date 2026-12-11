**🇧🇷 Português** | [🇺🇸 English](README.en.md)

# ParaBank — Automação de Testes Web

Projeto de automação de testes web baseado em BDD para a aplicação [ParaBank](https://parabank.parasoft.com/parabank/index.htm), desenvolvido com Python, Behave e Selenium WebDriver.

O projeto foi concebido para cobrir cenários positivos e negativos de cadastro de usuários, autenticação e transferência de fundos, com foco em especificações legíveis, código de automação reutilizável e cenários de teste independentes.

## Status do projeto

A infraestrutura de automação foi implementada e validada localmente. Os cenários de teste funcionais e seus respectivos Page Objects estão em desenvolvimento. O escopo e a estrutura de diretórios apresentados a seguir descrevem a solução planejada; nem todos os arquivos ou cenários estão disponíveis neste momento.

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
- Acesso à internet para instalar as dependências, acessar o ParaBank e permitir que o Selenium Manager obtenha um driver compatível, quando necessário.

O VS Code é opcional. Em condições normais, não é necessário utilizar uma IDE específica, instalar o Behave globalmente ou instalar o ChromeDriver manualmente.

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

O Chrome deve abrir e fechar sem lançar uma exceção. O Selenium Manager resolve automaticamente o driver do navegador quando ainda não há um driver compatível disponível. A primeira execução pode exigir um download.

## Execução dos testes

Após a implementação das features funcionais, execute a suíte completa a partir da raiz do projeto:

```bash
python -m behave
```

Para executar sem uma janela visível do navegador:

```bash
python -m behave -D headless=true
```

Para validar o vínculo entre os cenários Gherkin e os Step Definitions, sem executar os steps:

```bash
python -m behave --dry-run
```

Para executar somente os cenários funcionais que utilizam o navegador:

```bash
python -m behave --tags="@web and not @setup"
```

Para executar uma funcionalidade específica (quando o respectivo arquivo estiver disponível):

```bash
python -m behave features/register/register.feature
python -m behave features/login/login.feature
python -m behave features/transfer/transfer.feature
```

Os cenários locais de validação da infraestrutura, identificados pela tag `@setup`, são excluídos da execução padrão e não fazem parte da suíte de testes distribuída. Até que os arquivos de features funcionais sejam adicionados, uma cópia recém-obtida do repositório poderá informar que não existem features ou cenários para executar. Isso é esperado no estágio atual de desenvolvimento.

### Configuração de execução

O arquivo `behave.ini` centraliza as configurações do executor de testes e os parâmetros personalizados de execução.

| Parâmetro | Valor padrão | Finalidade |
| --- | --- | --- |
| `base_url` | `https://parabank.parasoft.com/parabank/index.htm` | Endereço de entrada da aplicação sob teste |
| `browser` | `chrome` | Seleção do navegador (somente Chrome atualmente) |
| `headless` | `false` | Controle da visibilidade do navegador |
| `timeout` | `10` | Tempo limite das esperas explícitas por elementos, em segundos |

Os parâmetros personalizados podem ser sobrescritos durante a execução, sem modificar o código-fonte:

```bash
python -m behave -D headless=true -D timeout=20
```

O parâmetro `timeout` controla as esperas explícitas por elementos, não a duração máxima do teste completo ou do carregamento da página.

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

```text
Feature (Given / When / Then)
    └── Step Definitions
        ├── Data
        ├── Actions
        │   └── Interactions
        │       ├── Elements (localizadores)
        │       └── Core → Selenium WebDriver
        └── Questions
            ├── Elements (localizadores)
            └── Core → Selenium WebDriver
```

As Actions compõem interações específicas da página. Tanto Interactions quanto Questions utilizam Elements para obter localizadores e Core para realizar operações genéricas do navegador. Elements fornece as definições dos localizadores, mas não executa comandos no navegador.

A utilização prevista é que um step de login invoque uma Action parametrizada, responsável por preencher o nome de usuário e a senha e submeter o formulário. Um step posterior consulta o estado resultante da aplicação e valida o comportamento esperado. A mesma Action pode atender a cenários de login válido e inválido sem duplicar a sequência de interações.

### Decisões arquiteturais

- **Separação de responsabilidades:** localizadores, comportamentos de componentes, operações compostas e consultas de estado possuem papéis distintos. Uma alteração de localizador deve, normalmente, ficar restrita ao módulo Elements.
- **Composição e herança:** Actions utilizam composição com Interactions; Interactions e Questions reutilizam comportamentos genéricos por meio de `BasePage`. As assertions de negócio permanecem nos Step Definitions, e não nos Page Objects.
- **Modularidade pragmática:** os quatro módulos de cada página representam uma convenção organizacional, não uma estrutura obrigatória de arquivos. Módulos e métodos são introduzidos somente quando acrescentam clareza, reusabilidade ou manutenibilidade, em alinhamento com os princípios KISS e YAGNI. Um POM convencional de classe única por página também seria válido para uma suíte pequena; a abordagem em camadas assume o custo de arquivos e importações adicionais em troca de limites explícitos entre responsabilidades.
- **Implicit Namespace Packages:** o projeto omite intencionalmente os arquivos vazios `__init__.py`, utilizando o suporte do Python a pacotes de namespace implícitos ([PEP 420](https://peps.python.org/pep-0420/)). A execução deve partir da raiz do repositório para disponibilizar os módulos locais no caminho de importação. Pacotes regulares podem ser introduzidos caso surjam conflitos de importação ou requisitos de empacotamento.
- **Esperas explícitas (Explicit Waits):** as operações compartilhadas do Selenium utilizam `WebDriverWait` e condições esperadas, em vez de esperas fixas como estratégia padrão de sincronização. Condições mais específicas podem ser adicionadas para componentes dinâmicos quando necessário.
- **Ciclo de vida do navegador:** `environment.py` lê os parâmetros de execução do `behave.ini` e cria um novo WebDriver para cada cenário identificado pela tag `@web`. O método `context.add_cleanup()` registra o encerramento do navegador durante a limpeza do contexto do cenário, inclusive quando um step falha.
- **Independência dos cenários:** cada cenário funcional deve estabelecer suas próprias precondições e não depender do sucesso de outro cenário. Uma nova instância do navegador isola o estado da sessão, mas não os dados persistidos na aplicação; usuários únicos e dados controlados de contas serão utilizados conforme necessário.
- **Legibilidade do BDD:** os cenários são agrupados por funcionalidade e escritos em inglês, no nível do comportamento de negócio. `Scenario Outline` e `Examples` serão utilizados quando contribuírem para a cobertura e a legibilidade.

## Escopo funcional

| Funcionalidade | Cobertura planejada |
| --- | --- |
| Cadastro de usuários | Cadastro válido e cenários negativos de validação. |
| Autenticação | Credenciais válidas e inválidas. |
| Transferência de fundos | Transferências válidas e cenários de entradas inválidas ou regras de negócio. |

A matriz definitiva de cenários e os resultados esperados serão fundamentados nos testes exploratórios do ParaBank. Por se tratar de uma aplicação pública de demonstração, o comportamento observado pode divergir de regras bancárias convencionais. Devem ser utilizados exclusivamente dados de teste sintéticos, e as configurações compartilhadas da aplicação não devem ser modificadas.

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
