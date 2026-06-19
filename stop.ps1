$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent $MyInvocation.MyCommand.Path
$PidFile = Join-Path $Root ".dictationpad.pid"

if (-not (Test-Path $PidFile)) {
    Write-Host "No PID file; nothing to stop."
    exit 0
}

$pidText = (Get-Content $PidFile -Raw).Trim()
$procId = 0
[int]::TryParse($pidText, [ref]$procId) | Out-Null
if ($procId -ne 0) {
    $p = Get-Process -Id $procId -ErrorAction SilentlyContinue
    if ($p) {
        Stop-Process -Id $procId -Force
        Write-Host "Stopped DictationPad (PID $procId)"
    } else {
        Write-Host "Process $procId not running"
    }
}
Remove-Item $PidFile -Force -ErrorAction SilentlyContinue
