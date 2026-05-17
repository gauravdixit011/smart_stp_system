@echo off
:: This batch file sets up the Django development environment by creating a virtual environment, installing necessary packages, applying database migrations, and starting the development server.
:: Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Python is not installed. Please install Python and try again.
    pause
    exit /b
)
:: Create a virtual environment named 'venv'
echo Creating virtual environment...
python -m venv venv

:: Activate the virtual environment
call venv\Scripts\activate

:: Upgrade pip to the latest version
echo Upgrading pip...
pip install --upgrade pip

:: Install Django
echo Installing Django...
pip install django

:: Install required packages
echo Installing required packages...
pip install -r requirements.txt

:: Apply any new database migrations
echo Applying database migrations...
python manage.py migrate

:: Create a superuser for the admin interface
echo Creating superuser...
python manage.py createsuperuser


:: Start the development server
echo Starting Django Server...
python manage.py runserver
pause
