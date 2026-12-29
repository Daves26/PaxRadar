# Compila Check-in Radar. Uso: powershell -ExecutionPolicy Bypass -File build.ps1 [-Test]
param([switch]$Test, [string]$Toolchain = "$env:USERPROFILE\blood-dev")
$ErrorActionPreference = 'Stop'
Set-Location $PSScriptRoot
$env:PATH = "$Toolchain\blood\bin;$Toolchain\llvm\bin;$env:PATH"
$env:BLOOD_CC = "$Toolchain\llvm\bin\clang.exe"
$env:BLOOD_JOBS = '2'

if ($Test) {
    # Las pruebas de `win` no se incluyen: sobrescriben el portapapeles.
    blood test model feed geo app
    if ($LASTEXITCODE -ne 0) { throw 'Hay pruebas que fallan' }
}

$tmp = Join-Path $PSScriptRoot 'CheckinRadar.new.exe'
blood build app.main --release --lto thin -o $tmp
if ($LASTEXITCODE -ne 0) { throw 'La compilacion ha fallado' }

# Marca el ejecutable como aplicacion de ventana (Subsystem = 2) para que no abra una consola.
$b = [IO.File]::ReadAllBytes($tmp)
$at = [BitConverter]::ToInt32($b, 60) + 24 + 68
if ($b[$at] -ne 2 -and $b[$at] -ne 3) { throw 'Cabecera PE inesperada' }
$b[$at] = 2
[IO.File]::WriteAllBytes($tmp, $b)

# Windows no deja sobrescribir un programa abierto, pero si renombrarlo: la app en uso sigue hasta que se cierre.
$exe = Join-Path $PSScriptRoot 'CheckinRadar.exe'
$old = Join-Path $PSScriptRoot 'CheckinRadar.old.exe'
if (Test-Path $old) { try { Remove-Item $old -ErrorAction Stop } catch { $old = Join-Path $PSScriptRoot "CheckinRadar.old.$PID.exe" } }
if (Test-Path $exe) { Move-Item $exe $old }
Move-Item $tmp $exe
try { Remove-Item $old -ErrorAction Stop } catch { if (Test-Path $old) { Write-Host 'La version anterior sigue abierta: cierrala y abre la nueva.' } }
Write-Host 'Listo: CheckinRadar.exe'
