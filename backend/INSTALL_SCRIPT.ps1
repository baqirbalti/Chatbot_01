# PowerShell Script to Help with Python 3.11 Setup
# Run this script to check your setup and guide you

Write-Host "=== Python 3.11 + C++ Build Tools Setup Helper ===" -ForegroundColor Cyan
Write-Host ""

# Check Python version
Write-Host "1. Checking Python installation..." -ForegroundColor Yellow
$pythonVersion = python --version 2>&1
Write-Host "   Current Python: $pythonVersion" -ForegroundColor White

if ($pythonVersion -like "*3.11*") {
    Write-Host "   ✅ Python 3.11 detected!" -ForegroundColor Green
    $pythonPath = "python"
} elseif ($pythonVersion -like "*3.14*") {
    Write-Host "   ⚠️  Python 3.14 detected. We need Python 3.11." -ForegroundColor Yellow
    Write-Host "   Please install Python 3.11 from: https://www.python.org/downloads/release/python-31111/" -ForegroundColor Yellow
    
    # Try to find Python 3.11
    Write-Host "   Searching for Python 3.11..." -ForegroundColor Yellow
    $python311 = Get-ChildItem "C:\Users\$env:USERNAME\AppData\Local\Programs\Python" -Recurse -Filter "python.exe" -ErrorAction SilentlyContinue | 
        Where-Object { $_.VersionInfo.FileVersion -like "3.11*" } | 
        Select-Object -First 1 -ExpandProperty FullName
    
    if ($python311) {
        Write-Host "   ✅ Found Python 3.11 at: $python311" -ForegroundColor Green
        $pythonPath = $python311
    } else {
        Write-Host "   ❌ Python 3.11 not found. Please install it first." -ForegroundColor Red
        exit 1
    }
} else {
    Write-Host "   ⚠️  Unexpected Python version: $pythonVersion" -ForegroundColor Yellow
    $pythonPath = "python"
}

Write-Host ""

# Check C++ Build Tools
Write-Host "2. Checking C++ Build Tools..." -ForegroundColor Yellow
$clPath = where.exe cl 2>$null
if ($clPath) {
    Write-Host "   ✅ C++ Build Tools found at: $clPath" -ForegroundColor Green
} else {
    Write-Host "   ❌ C++ Build Tools not found!" -ForegroundColor Red
    Write-Host "   Please install from: https://visualstudio.microsoft.com/visual-cpp-build-tools/" -ForegroundColor Yellow
    Write-Host "   Select 'Desktop development with C++' workload" -ForegroundColor Yellow
}

Write-Host ""

# Check if venv exists
Write-Host "3. Checking virtual environment..." -ForegroundColor Yellow
if (Test-Path "venv") {
    Write-Host "   ⚠️  Old venv folder exists. We'll recreate it." -ForegroundColor Yellow
    $recreateVenv = Read-Host "   Delete old venv and create new one? (y/n)"
    if ($recreateVenv -eq "y" -or $recreateVenv -eq "Y") {
        Remove-Item -Recurse -Force venv
        Write-Host "   ✅ Old venv deleted" -ForegroundColor Green
    }
}

if (-not (Test-Path "venv")) {
    Write-Host "   Creating new virtual environment with Python 3.11..." -ForegroundColor Yellow
    & $pythonPath -m venv venv
    if ($LASTEXITCODE -eq 0) {
        Write-Host "   ✅ Virtual environment created!" -ForegroundColor Green
    } else {
        Write-Host "   ❌ Failed to create virtual environment" -ForegroundColor Red
        exit 1
    }
} else {
    Write-Host "   ✅ Virtual environment exists" -ForegroundColor Green
}

Write-Host ""

# Activate venv and check version
Write-Host "4. Activating virtual environment..." -ForegroundColor Yellow
& ".\venv\Scripts\Activate.ps1"
$venvPython = ".\venv\Scripts\python.exe"
$venvVersion = & $venvPython --version
Write-Host "   Virtual env Python: $venvVersion" -ForegroundColor White

if ($venvVersion -like "*3.11*") {
    Write-Host "   ✅ Correct Python version in venv!" -ForegroundColor Green
} else {
    Write-Host "   ⚠️  Wrong Python version in venv. Please recreate it." -ForegroundColor Yellow
}

Write-Host ""

# Check pip
Write-Host "5. Checking pip..." -ForegroundColor Yellow
& $venvPython -m pip --version
Write-Host "   Upgrading pip..." -ForegroundColor Yellow
& $venvPython -m pip install --upgrade pip --quiet
Write-Host "   ✅ Pip upgraded" -ForegroundColor Green

Write-Host ""

# Summary
Write-Host "=== Setup Summary ===" -ForegroundColor Cyan
Write-Host "Python: $venvVersion" -ForegroundColor White
if ($clPath) {
    Write-Host "C++ Build Tools: ✅ Installed" -ForegroundColor Green
} else {
    Write-Host "C++ Build Tools: ❌ Not Installed" -ForegroundColor Red
}
Write-Host "Virtual Environment: ✅ Ready" -ForegroundColor Green
Write-Host ""

if ($clPath) {
    Write-Host "✅ Ready to install packages!" -ForegroundColor Green
    Write-Host "Run: pip install -r requirements.txt" -ForegroundColor Yellow
} else {
    Write-Host "⚠️  Install C++ Build Tools first, then run:" -ForegroundColor Yellow
    Write-Host "   pip install -r requirements.txt" -ForegroundColor Yellow
}

Write-Host ""
Write-Host "To activate venv later, run:" -ForegroundColor Cyan
Write-Host "   .\venv\Scripts\Activate.ps1" -ForegroundColor White
