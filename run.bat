@echo off
echo ==========================================
echo   Text Analyzer Microservice Manager
echo ==========================================

if "%1"=="" goto usage
if "%1"=="build" goto build
if "%1"=="up" goto up
if "%1"=="logs" goto logs
if "%1"=="test" goto test
if "%1"=="down" goto down
if "%1"=="clean" goto clean

:usage
echo Usage: run.bat [build^|up^|logs^|test^|down^|clean]
goto end

:build
echo [INFO] Building Docker image...
docker-compose build
goto end

:up
echo [INFO] Starting service in background...
docker-compose up -d
echo [INFO] Waiting for service to start (5 seconds)...
timeout /t 5 /nobreak >nul
docker ps --filter "name=text_api"
goto end

:logs
docker-compose logs -f text-analyzer
goto end

:test
echo [INFO] Running local unit tests (pytest)...
pytest test_main.py -v
echo.
echo [INFO] Testing running container endpoints...
echo.
echo --- Healthcheck ---
curl -s http://localhost:8000/health
echo.
echo.
echo --- Single Log Analysis ---
curl -s -X POST "http://localhost:8000/analyze/log" -H "Content-Type: application/json" -d "{\"log_line\": \"2026-06-10 16:35:09 ERROR [nginx] Connection refused from 192.168.1.50\"}"
echo.
echo.
echo --- Batch Log Analysis ---
curl -s -X POST "http://localhost:8000/analyze/batch" -H "Content-Type: application/json" -d "{\"log_lines\": [\"2026-06-10 10:00:00 INFO [app] Started\", \"2026-06-10 10:05:00 ERROR [db] Timeout\", \"malformed line\"]}"
echo.
goto end

:down
echo [INFO] Stopping and removing containers...
docker-compose down
goto end

:clean
echo [INFO] Full cleanup (containers, images, volumes)...
docker-compose down -v --rmi all
goto end

:end