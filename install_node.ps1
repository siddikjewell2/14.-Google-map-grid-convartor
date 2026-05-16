# Bangladesh Grid Map - Node.js Installer
# Save as: install_node.ps1 and run

Write-Host "=========================================" -ForegroundColor Cyan
Write-Host "Bangladesh Grid Map - Development Setup" -ForegroundColor Cyan
Write-Host "=========================================" -ForegroundColor Cyan
Write-Host "`n"

# Administrator চেক
$isAdmin = ([Security.Principal.WindowsPrincipal] [Security.Principal.WindowsIdentity]::GetCurrent()).IsInRole([Security.Principal.WindowsBuiltInRole] "Administrator")
if (-not $isAdmin) {
    Write-Host "Warning: Run as Administrator for best results" -ForegroundColor Yellow
    Write-Host "Right-click PowerShell -> 'Run as Administrator'" -ForegroundColor Yellow
    Write-Host "`n"
}

# ইনস্টলেশন অপশন
Write-Host "Select installation method:" -ForegroundColor Yellow
Write-Host "1. Chocolatey (Recommended)" -ForegroundColor White
Write-Host "2. Direct Download" -ForegroundColor White
Write-Host "3. Winget (Windows 11)" -ForegroundColor White
Write-Host "4. Scoop" -ForegroundColor White
Write-Host "`n"

$choice = Read-Host "Enter choice (1-4) [Default: 1]"
if (-not $choice) { $choice = "1" }

switch ($choice) {
    "1" {
        Write-Host "Installing via Chocolatey..." -ForegroundColor Green
        
        # Chocolatey ইনস্টল
        try {
            Set-ExecutionPolicy Bypass -Scope Process -Force
            [System.Net.ServicePointManager]::SecurityProtocol = [System.Net.ServicePointManager]::SecurityProtocol -bor 3072
            iex ((New-Object System.Net.WebClient).DownloadString('https://community.chocolatey.org/install.ps1'))
            
            # Node.js ইনস্টল
            choco install nodejs-lts -y
        } catch {
            Write-Host "Chocolatey installation failed. Trying direct method..." -ForegroundColor Red
            & {$choice = "2"}
        }
    }
    
    "2" {
        Write-Host "Installing via Direct Download..." -ForegroundColor Green
        
        # লেটেস্ট LTS ভার্সন
        $latestLTS = "20.11.0"
        $url = "https://nodejs.org/dist/v$latestLTS/node-v$latestLTS-x64.msi"
        $installer = "$env:TEMP\nodejs-$latestLTS.msi"
        
        # ডাউনলোড
        Write-Host "Downloading Node.js..." -ForegroundColor Yellow
        Invoke-WebRequest -Uri $url -OutFile $installer
        
        # ইনস্টল
        Write-Host "Installing..." -ForegroundColor Yellow
        Start-Process msiexec.exe -Wait -ArgumentList "/i `"$installer`" /quiet /norestart"
        
        # ক্লিন আপ
        Remove-Item $installer -ErrorAction SilentlyContinue
    }
    
    "3" {
        Write-Host "Installing via Winget..." -ForegroundColor Green
        winget install OpenJS.NodeJS.LTS
    }
    
    "4" {
        Write-Host "Installing via Scoop..." -ForegroundColor Green
        Set-ExecutionPolicy RemoteSigned -Scope CurrentUser
        irm get.scoop.sh | iex
        scoop install nodejs
    }
}

# ইনস্টলেশন ভেরিফিকেশন
Write-Host "`n=== Verifying Installation ===" -ForegroundColor Cyan

# 10 সেকেন্ড অপেক্ষা
Write-Host "Waiting for installation to complete..." -ForegroundColor Yellow
Start-Sleep -Seconds 10

# পাথ রিফ্রেশ
$env:Path = [System.Environment]::GetEnvironmentVariable("Path","Machine") + ";" + [System.Environment]::GetEnvironmentVariable("Path","User")

# টেস্ট
$errors = @()

try {
    $nodeVer = node --version
    Write-Host "✓ Node.js: $nodeVer" -ForegroundColor Green
} catch {
    $errors += "Node.js not found"
    Write-Host "✗ Node.js not installed properly" -ForegroundColor Red
}

try {
    $npmVer = npm --version
    Write-Host "✓ npm: $npmVer" -ForegroundColor Green
} catch {
    $errors += "npm not found"
    Write-Host "✗ npm not installed properly" -ForegroundColor Red
}

if ($errors.Count -eq 0) {
    Write-Host "`n=========================================" -ForegroundColor Green
    Write-Host "SUCCESS: Node.js and npm installed!" -ForegroundColor Green
    Write-Host "=========================================" -ForegroundColor Green
    
    # আপনার electron প্রজেক্ট সেটআপ
    Write-Host "`n=== Setting up your project ===" -ForegroundColor Cyan
    Write-Host "Current directory: $(Get-Location)" -ForegroundColor White
    
    # package.json চেক
    if (Test-Path "package.json") {
        Write-Host "Installing project dependencies..." -ForegroundColor Yellow
        npm install
        Write-Host "✓ Dependencies installed" -ForegroundColor Green
        
        Write-Host "`nTo run the app: npm start" -ForegroundColor Cyan
        Write-Host "To build EXE: npm run build" -ForegroundColor Cyan
    } else {
        Write-Host "package.json not found in current directory" -ForegroundColor Yellow
    }
    
} else {
    Write-Host "`n=========================================" -ForegroundColor Red
    Write-Host "There were issues with installation:" -ForegroundColor Red
    $errors | ForEach-Object { Write-Host "  - $_" -ForegroundColor Red }
    Write-Host "=========================================" -ForegroundColor Red
    Write-Host "`nTry these solutions:" -ForegroundColor Yellow
    Write-Host "1. Restart your computer" -ForegroundColor White
    Write-Host "2. Run PowerShell as Administrator" -ForegroundColor White
    Write-Host "3. Manually download from: https://nodejs.org/" -ForegroundColor White
}

Write-Host "`nPress any key to continue..."
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")