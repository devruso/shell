import os
import sys
from parser import Parser
from executor import Executor


class Shell:
    def __init__(self, prompt='> '):
        self.prompt = prompt
        # Detecta modo de execução para exibição — prioriza Windows quando aplicável
        self.is_windows = os.name == 'nt'

    def write(self, text):
        # Use escrita de alto nível no Windows/PowerShell para evitar problemas com os.write
        if os.name == 'nt':
            sys.stdout.write(text)
            sys.stdout.flush()
            return
        try:
            os.write(1, text.encode())
        except OSError:
            # fallback para ambientes onde os.write pode falhar
            sys.stdout.write(text)

    def write_err(self, text):
        if os.name == 'nt':
            sys.stderr.write(text)
            sys.stderr.flush()
            return
        try:
            os.write(2, text.encode())
        except OSError:
            sys.stderr.write(text)

    def run(self):
        # Banner curto informando o modo ativo (útil em demonstrações no Windows)
        mode = 'Windows (subprocess fallback)' if self.is_windows else 'POSIX (fork/exec)'
        self.write(f"Modo ativo: {mode}\n")

        while True:
            # Exibe prompt e lê linha
            # No Windows, `input()` mostra prompt internamente; portanto, passamos o prompt.
            if os.name == 'nt':
                try:
                    line = input(self.prompt)
                except EOFError:
                    break
            else:
                self.write(self.prompt)
                line = Parser.read_line()
            if line is None:
                break
            line = line.strip()
            if line == "":
                continue

            # Parse
            args = Parser.parse(line)
            if not args:
                continue

            # Builtins: exit e cd
            if args[0] == 'exit':
                self.write('Saindo...\n')
                break

            if args[0] == 'cd':
                target = args[1] if len(args) > 1 else os.path.expanduser('~')
                try:
                    os.chdir(target)
                except OSError as e:
                    self.write_err(f"cd: {e}\n")
                continue

            # Builtins para exibir arquivo de forma portátil (evita problemas de encoding)
            if args[0] in ('cat', 'type') and len(args) > 1:
                filename = args[1]
                try:
                    # Abrir em utf-8 e substituir caracteres inválidos para evitar mojibake
                    with open(filename, 'r', encoding='utf-8', errors='replace') as f:
                        for line in f:
                            self.write(line)
                except FileNotFoundError:
                    self.write_err(f"O sistema não pode encontrar o arquivo especificado: {filename}\n")
                except OSError as e:
                    self.write_err(f"erro ao ler {filename}: {e}\n")
                continue

            # Executa comando externo
            try:
                Executor.run_command(args)
            except Exception as e:
                self.write_err(f"erro: {e}\n")


def main():
    shell = Shell(prompt='> ')
    try:
        shell.run()
    except KeyboardInterrupt:
        print('\nRecebido Ctrl+C — saindo')


if __name__ == '__main__':
    main()
