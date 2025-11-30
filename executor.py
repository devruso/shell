import os
import sys
import subprocess

# Mapeamentos simples para comandos Unix -> Windows (cmd/powershell)
UNIX_TO_WIN = {
    'ls': 'dir',
    'cat': 'type',
}

# Detecta se estamos em Windows. O executor prioriza o caminho de compatibilidade
# quando `IS_WINDOWS` é True.
IS_WINDOWS = os.name == 'nt'


class Executor:
    """Executa comandos.

    Comportamento por plataforma:
    - Windows (`IS_WINDOWS`): usa múltiplas estratégias com `subprocess` para compatibilidade.
    - POSIX (não Windows): tenta `fork()` + `execvp()` e `waitpid()`.
    """

    @staticmethod
    def run_command(args):
        if not args:
            return

        # Se estamos explicitamente em Windows, executar o caminho de compatibilidade
        if IS_WINDOWS:
            cmdline = ' '.join(args)
            # Se for um comando Unix comum, tente mapear para equivalente Windows
            if args and args[0].lower() in UNIX_TO_WIN:
                mapped = UNIX_TO_WIN[args[0].lower()]
                mapped_cmdline = ' '.join([mapped] + args[1:])
                try:
                    completed = subprocess.run(mapped_cmdline, shell=True, check=False)
                    return completed.returncode
                except subprocess.SubprocessError:
                    # continua para as outras tentativas
                    pass

            # 1) tentar executar diretamente (programa .exe ou script)
            try:
                completed = subprocess.run(args, check=False)
                return completed.returncode
            except (FileNotFoundError, OSError):
                # tenta outras estratégias
                pass

            # 2) tentar via shell (usa COMSPEC / cmd)
            try:
                completed = subprocess.run(cmdline, shell=True, check=False)
                return completed.returncode
            except subprocess.SubprocessError:
                pass

            # 3) tentar explicitamente via PowerShell
            try:
                completed = subprocess.run(["powershell", "-Command", cmdline], check=False)
                return completed.returncode
            except (FileNotFoundError, OSError, subprocess.SubprocessError) as e:
                sys.stderr.write(f"erro ao executar {args[0]}: {e}\n")
            return 1

        # POSIX: tentar fork/exec (caminho demonstrativo de syscalls)
        if hasattr(os, "fork"):
            try:
                pid = os.fork()
            except OSError as e:
                os.write(2, f"fork falhou: {e}\n".encode())
                return

            if pid == 0:
                # Processo filho: substitui com execvp
                try:
                    os.execvp(args[0], args)
                except FileNotFoundError:
                    os.write(2, f"comando não encontrado: {args[0]}\n".encode())
                except Exception as e:
                    os.write(2, f"erro ao executar {args[0]}: {e}\n".encode())
                try:
                    os._exit(1)
                except Exception:
                    sys.exit(1)
            else:
                try:
                    _, status = os.waitpid(pid, 0)
                except ChildProcessError:
                    return
                return status
        else:
            # Caso improvável: sistema não Windows e sem fork (edge case)
            try:
                completed = subprocess.run(args, check=False)
                return completed.returncode
            except Exception as e:
                sys.stderr.write(f"erro ao executar {args[0]}: {e}\n")
                return 1
