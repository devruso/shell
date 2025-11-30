@echo off
REM Build helper para Windows (cmd.exe)
REM - Cria venv se não existir
REM - Ativa venv
REM - Instala dependências de requirements.txt
REM - Gera EXE com PyInstaller

set VENV_DIR=shell_env

if not exist %VENV_DIR% (
    echo Criando virtualenv em %VENV_DIR%...
    python -m venv %VENV_DIR%
) else (
    echo Virtualenv ja existe em %VENV_DIR%
)

echo Ativando virtualenv...
call %VENV_DIR%\Scripts\activate.bat

echo Instalando dependencias (requirements.txt) usando o python do venv...
%VENV_DIR%\Scripts\python -m pip install --upgrade pip
%VENV_DIR%\Scripts\python -m pip install -r requirements.txt

echo Gerando executavel com PyInstaller (usando python -m PyInstaller)...
%VENV_DIR%\Scripts\python -m PyInstaller --onefile --console --name minishell --add-data "README.md;." shell.py

echo Build concluido. Executavel em dist\minishell.exe
pause
