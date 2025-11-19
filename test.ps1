# 1. Start the FastAPI server in the background
$server = Start-Process `
    -FilePath "uvicorn" `
    -ArgumentList "app.main:app --host 0.0.0.0 --port 8000" `
    -PassThru

# 2. Wait a bit for server to start
Start-Sleep -Seconds 3

# 3. Run Newman tests
newman run `
  --env-var baseUrl="http://localhost:8000" `
  --env-var username="rupesh" `
  https://raw.githubusercontent.com/UXGorilla/hiring-backend/main/collection.json

$exitCode = $LASTEXITCODE

# 4. Stop the server
if ($server -ne $null) {
    Stop-Process -Id $server.Id -Force
}

# 5. Exit with Newman's exit code
exit $exitCode
