$env:DATABASE_URL = if ($env:DATABASE_URL) {
    $env:DATABASE_URL
} else {
    "sqlite:///./marketplace.db"
}

Set-Location (Resolve-Path "$PSScriptRoot\..")
& ".\.venv\Scripts\python.exe" -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
