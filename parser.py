import os
import shlex

# Detecta se estamos em ambiente Windows. O código prioriza o caminho Windows/fallback
# quando `os.name == 'nt'`. Em sistemas POSIX (Linux/WSL) a implementação demonstra
# chamadas ao sistema como `os.read()` conforme o requisito acadêmico.
IS_WINDOWS = os.name == 'nt'


class Parser:
    """Leitura e parsing de linha de comando.

    Notas:
    - Em Windows (`IS_WINDOWS == True`) a leitura usa `input()` para máxima compatibilidade
      com `cmd`/`PowerShell`.
    - Em POSIX (Linux/WSL) a leitura demonstra o uso de `os.read()` (baixo nível).
    """

    @staticmethod
    def read_line(timeout_bytes=4096):
        # Windows: usar input() — compatível com PowerShell/cmd
        if IS_WINDOWS:
            try:
                return input()
            except EOFError:
                return ""

        # POSIX: leitura de baixo nível via os.read() para demonstrar syscalls
        try:
            data = b""
            while True:
                chunk = os.read(0, timeout_bytes)
                if not chunk:
                    break
                data += chunk
                if b"\n" in chunk:
                    break
            if not data:
                return ""
            line = data.decode(errors="ignore")
            return line.rstrip("\n")
        except OSError:
            # Fallback para casos em que a operação de leitura em baixo nível não é suportada
            try:
                return input()
            except EOFError:
                return ""

    @staticmethod
    def parse(line):
        if line is None:
            return []
        # Usamos shlex.split para tratar aspas corretamente
        try:
            parts = shlex.split(line)
            return parts
        except ValueError:
            # Em caso de parsing inválido (ex.: aspas não fechadas), cair em split simples
            return line.strip().split()
