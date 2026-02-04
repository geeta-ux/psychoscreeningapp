# Run Django on Port 80
# Note: This requires Administrator privileges.

Write-Host "Starting Django server on port 80..." -ForegroundColor Cyan
python manage.py runserver 0.0.0.0:80
