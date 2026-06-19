$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $Root
$PidFile = Join-Path $Root ".dictationpad.pid"

if (Test-Path $PidFile) {
    $old = Get-Content $PidFile -Raw
    $oldPid = 0
    [int]::TryParse($old.Trim(), [ref]$oldPid) | Out-Null
    if ($oldPid -ne 0) {
        $p = Get-Process -Id $oldPid -ErrorAction SilentlyContinue
        if ($p) {
            Write-Host "DictationPad already running (PID $oldPid)"
            exit 1
        }
    }
}

$VenvPython = Join-Path $Root ".venv\Scripts\python.exe"
if (-not (Test-Path $VenvPython)) {
    Write-Host "Create venv first: py -3.12 -m venv .venv ; .\.venv\Scripts\python.exe -m pip install -e .\backend"
    exit 1
}

$DataDir = Join-Path $Root "data"
New-Item -ItemType Directory -Force -Path $DataDir | Out-Null
$LogFile = Join-Path $DataDir "uvicorn.log"

$env:PYTHONPATH = Join-Path $Root "backend"
$child = Start-Process -FilePath $VenvPython -ArgumentList @(
    "-m", "uvicorn", "dictationpad.main:app",
    "--host", "127.0.0.1", "--port", "8000"
) -PassThru -WindowStyle Hidden -WorkingDirectory $Root `
    -RedirectStandardOutput $LogFile -RedirectStandardError $LogFile

Set-Content -Path $PidFile -Value $child.Id

# Use localhost (not 127.0.0.1) so origin matches cookies if you also use localhost elsewhere.
$BaseUrl = "http://localhost:8000"
Write-Host ""
Write-Host "DictationPad started (PID $($child.Id))."
Write-Host ""
Write-Host "  App URL:     $BaseUrl"
Write-Host "  API docs:    $BaseUrl/docs"
Write-Host "  Health JSON: $BaseUrl/api/health  (paste in Chrome address bar — not IDE preview)"
Write-Host "  Log file:    $LogFile"
Write-Host ""

if ($env:DICTATIONPAD_NO_BROWSER -ne "1") {
    Write-Host "  Opening $BaseUrl in your default browser (top-level tab)…"
    Start-Sleep -Seconds 1
    Start-Process $BaseUrl
    Write-Host "  (Set DICTATIONPAD_NO_BROWSER=1 to skip opening a browser.)"
}
else {
    Write-Host "  Open $BaseUrl in Chrome: paste into the address bar of a normal window."
}
Write-Host ""
Write-Host '  If you see "chrome-error://chromewebdata" / "Domains must match":'
Write-Host "  close the IDE Simple Browser; double-click launch-url.bat; or paste the URL in Chrome’s address bar."
Write-Host ""
