# Thin wrapper: runs install.py with the interpreter you name. All behaviour lives in install.py.
#   .\install.ps1 -Python C:\path\to\python.exe [-Release v2.3 | -FromCheckout] [-Replace] [-DryRun] [-Uninstall] [-ConfigDir <folder>] [-OldCheckout <old path>]
# It installs a numbered release of this checkout (the newest tag, or the one -Release names), not the live files.
# -FromCheckout links this checkout's own skills instead, for development only.
param(
    [Parameter(Mandatory = $true)][string]$Python,
    [string]$Release,
    [switch]$FromCheckout,
    [switch]$Replace,
    [switch]$DryRun,
    [switch]$Uninstall,
    [string]$ConfigDir,
    [string]$OldCheckout
)
$ErrorActionPreference = 'Stop'
if (-not (Test-Path -LiteralPath $Python -PathType Leaf)) { Write-Error "Interpreter not found: $Python"; exit 1 }
$argv = @((Join-Path $PSScriptRoot 'install.py'))
if ($Release) { $argv += @('--release', $Release) }
if ($FromCheckout) { $argv += '--from-checkout' }
if ($Replace) { $argv += '--replace' }
if ($DryRun) { $argv += '--dry-run' }
if ($Uninstall) { $argv += '--uninstall' }
if ($ConfigDir) { $argv += @('--config-dir', $ConfigDir) }
if ($OldCheckout) { $argv += @('--old-checkout', $OldCheckout) }
& $Python @argv
exit $LASTEXITCODE
