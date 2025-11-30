Mini Shell — README
================================

Este é o mini-shell em Python, desenvolvido como projeto para a disciplina de Sistemas Operacionais.

Resumo
------
O shell é simples: lê comandos do usuário, interpreta argumentos, cria processos (quando aplicável)
e executa programas externos. Em plataformas Unix (Linux/WSL) o código usa `os.fork()` e `os.execvp()`;
```markdown
# Mini Shell — README

Descrição
---------
Implementação educativa de um interpretador de comandos (mini‑shell) escrito em Python. O projeto tem por objetivo
demonstrar conceitos fundamentais de sistemas operacionais relacionados à criação e gestão de processos, substituição
de imagem do processo e sincronização entre processos.

Principais características
-------------------------
- Loop interativo com prompt.
- Parsing de linha de comando utilizando `shlex` para tratamento de aspas.
- Builtins essenciais: `cd` e `exit`.
- Builtin de visualização de arquivos (`cat`/`type`) com tratamento de codificação UTF‑8.
- Execução externa de programas: em Unix/WSL utiliza `os.fork()` + `os.execvp()` + `os.waitpid()`; em Windows utiliza `subprocess` como estratégia de compatibilidade.

Requisitos
----------
- Python 3.8+ (testado com Python 3.13).
- Opcional: `PyInstaller` para empacotamento em Windows.

Estrutura do repositório
------------------------
- `shell.py` — loop principal, prompt e builtins (`exit`, `cd`, `cat/type`).
- `parser.py` — leitura de entrada e parsing (possui implementação que demonstra `os.read()` em ambientes Unix).
- `executor.py` — execução de comandos externos (fork/exec em Unix; fallback com `subprocess` em Windows).
- `build.ps1`, `build.bat` — scripts auxiliares para empacotamento em Windows.
- `requirements.txt` — dependências utilizadas para empacotamento.

Uso (exemplos e comandos)
-------------------------
Observação: as instruções abaixo apresentam comandos para `PowerShell` e `cmd`. Em sistemas Unix (Linux/WSL) a execução
direta com `python shell.py` demonstrará as chamadas `fork`/`exec`.

1. Acesse a pasta do projeto:

```powershell
cd C:\Users\jamil\Documents\programming\shell
```

2. (Opcional) Criar e ativar ambiente virtual:

```cmd
python -m venv shell_env
shell_env\Scripts\activate.bat   # cmd.exe

# PowerShell (se necessário autorizar execução temporária):
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\shell_env\Scripts\Activate.ps1
```

3. Instalar dependências (com o venv ativado):

```powershell
pip install -r requirements.txt
```

4. Executar durante desenvolvimento:

```powershell
python shell.py
```

Comandos de exemplo aceitos pelo shell:

- `echo Olá mundo`
- `ls` (em Windows há mapeamento para `dir` quando aplicável)
- `cat README.md`
- `cd ..` e `exit`

Empacotamento (Windows)
-----------------------
O script `build.ps1` automatiza a criação do executável para Windows. Em linhas gerais, os passos realizados por esse script
incluem: uso do `python` do `venv`, garantia de que `pip` esteja disponível (`ensurepip` se necessário), atualização de `pip`/`setuptools`/`wheel`, instalação das dependências e execução do `PyInstaller` via `python -m PyInstaller`.

Exemplo de comando `PyInstaller` (equivalente ao que o script executa):

```powershell
python -m PyInstaller --onefile --console --name minishell --add-data "README.md;." shell.py
```

Observação conceitual: o executável gerado contém o interpretador Python e os arquivos do projeto para facilitar distribuição,
mas as demonstrações de chamadas ao sistema implementadas no código permanecem inalteradas (por exemplo, em ambientes Unix são
utilizados `fork`/`exec`).

Chamadas ao sistema e conceitos aplicados
---------------------------------------
- `fork()` — criação de novo processo (geração de novo PCB).
- `exec` (`os.execvp`) — substituição da imagem do processo.
- `wait` (`os.waitpid`) — sincronização e coleta do status de término.
- `read`/`write` — operações de I/O de baixo nível, demonstradas no `Parser` em ambientes Unix.

Relação com conceitos de sistemas operacionais
---------------------------------------------
O código foi estruturado para evidenciar o fluxo de execução: leitura → parsing → criação de processo → execução de novo programa → espera. Essa sequência permite demonstrar, de forma prática, os conceitos de PCB, estados de processo, e a diferença entre chamadas ao sistema e funções de biblioteca.

Limitações e extensões recomendadas
----------------------------------
- Redirecionamento (`>`, `<`), pipes (`|`) e controle de jobs (background/foreground) não estão implementados.
- Para demonstrar `fork`/`exec` reproduzidamente, recomenda‑se executar o shell em ambiente Unix ou WSL.
- Possíveis extensões: suporte a pipes, redirecionamento, histórico de comandos e autocompletar.

Depuração e execução do binário
-------------------------------
- Executar diretamente para testes: `python shell.py`.
- Executável gerado em Windows: `dist\\minishell.exe`.
- Se houver comportamento inesperado no executável, executar a partir de `cmd.exe` para visualizar mensagens de erro no console.

Contribuição e uso acadêmico
----------------------------
Este projeto foi desenvolvido com finalidade educativa e pode ser utilizado como material de apoio em demonstrações sobre processos e chamadas ao sistema. Para contribuições, favor abrir uma issue descrevendo a proposta de alteração.

```
.\shell_env\Scripts\Activate.ps1

```
