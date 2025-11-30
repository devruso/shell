# Build helper para PowerShell
param()

$VenvDir = "shell_env"

if (-not (Test-Path $VenvDir)) {
    Write-Output "Criando virtualenv em $VenvDir..."
    py -3 -m venv $VenvDir
} else {
    Write-Output "Virtualenv já existe em $VenvDir"
}

Write-Output "Ativando virtualenv (PowerShell)..."
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass -Force
.\$VenvDir\Scripts\Activate.ps1
Write-Output "(Não é necessário ativar o venv; usarei o python do venv diretamente.)"

$venvPath = Join-Path $PSScriptRoot $VenvDir
$python = Join-Path $venvPath "Scripts\python.exe"

if (-not (Test-Path $python)) {
    Write-Error "python do venv não encontrado em: $python";
    exit 1
}

Write-Output "Assegurando que pip exista no venv (ensurepip)..."
& $python -m ensurepip --upgrade
Write-Output "Atualizando pip e setuptools no venv..."
& $python -m pip install --upgrade pip setuptools wheel

Write-Output "Instalando dependências do requirements.txt..."
& $python -m pip install -r (Join-Path $PSScriptRoot 'requirements.txt')

Write-Output "Gerando executável com PyInstaller (via python -m PyInstaller)..."
& $python -m PyInstaller --onefile --console --name minishell --add-data "README.md;." shell.py

Write-Output "Build concluído. Executável em dist\minishell.exe"
