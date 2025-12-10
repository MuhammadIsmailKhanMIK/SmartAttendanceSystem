"""
Setup Script for Face Recognition System
========================================
Run this script to set up the system for first use
"""

import os
import sys
import subprocess
import mysql.connector
from pathlib import Path


def print_step(step, message):
    """Print a setup step"""
    print(f"\n{'='*60}")
    print(f"Step {step}: {message}")
    print('='*60)


def check_python_version():
    """Check if Python version is compatible"""
    print_step(1, "Checking Python Version")
    
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required")
        print(f"   Current version: {sys.version}")
        return False
    
    print(f"✅ Python {sys.version_info.major}.{sys.version_info.minor} detected")
    return True


def check_mysql_connection():
    """Check MySQL connection"""
    print_step(2, "Checking MySQL Connection")
    
    try:
        conn = mysql.connector.connect(
            host='localhost',
            user='root',
            password='',
            port=3306
        )
        print("✅ MySQL connection successful")
        conn.close()
        return True
    except mysql.connector.Error as e:
        print(f"❌ MySQL connection failed: {e}")
        print("   Please ensure XAMPP MySQL is running")
        return False


def create_database():
    """Create database if it doesn't exist"""
    print_step(3, "Creating Database")
    
    try:
        conn = mysql.connector.connect(
            host='localhost',
            user='root',
            password='',
            port=3306
        )
        cursor = conn.cursor()
        
        # Create database
        cursor.execute("CREATE DATABASE IF NOT EXISTS face_recognition_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci")
        print("✅ Database created or already exists")
        
        cursor.close()
        conn.close()
        return True
    except mysql.connector.Error as e:
        print(f"❌ Database creation failed: {e}")
        return False


def check_virtualenv():
    """Check if virtual environment exists, create if not"""
    venv_path = Path('venv')
    
    if not venv_path.exists():
        print("Creating virtual environment...")
        try:
            subprocess.check_call([sys.executable, '-m', 'venv', 'venv'])
            print("✅ Virtual environment created")
            return True
        except subprocess.CalledProcessError as e:
            print(f"❌ Failed to create virtual environment: {e}")
            return False
    
    print("✅ Virtual environment found")
    return True


def get_pip_command():
    """Get the pip command for the virtual environment"""
    if sys.platform == 'win32':
        return str(Path('venv/Scripts/pip.exe'))
    else:
        return str(Path('venv/bin/pip'))


def get_python_command():
    """Get the python command for the virtual environment"""
    if sys.platform == 'win32':
        return str(Path('venv/Scripts/python.exe'))
    else:
        return str(Path('venv/bin/python'))


def install_dependencies():
    """Install Python dependencies"""
    print_step(4, "Installing Python Dependencies")
    
    # Check/create virtual environment
    if not check_virtualenv():
        return False
    
    try:
        pip_cmd = get_pip_command()
        print(f"Using pip: {pip_cmd}")
        
        # First, upgrade pip to latest version
        print("Upgrading pip to latest version...")
        try:
            subprocess.check_call([pip_cmd, 'install', '--upgrade', 'pip'], 
                                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            print("✅ Pip upgraded successfully")
        except:
            print("⚠️  Could not upgrade pip, continuing anyway...")
        
        print("Installing packages from requirements.txt...")
        subprocess.check_call([pip_cmd, 'install', '-r', 'requirements.txt'])
        print("✅ Dependencies installed successfully")
        print("\n⚠️  IMPORTANT: Activate virtual environment before running the server:")
        if sys.platform == 'win32':
            print("   venv\\Scripts\\activate")
        else:
            print("   source venv/bin/activate")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install dependencies: {e}")
        print("\nTry installing manually:")
        print(f"   {get_pip_command()} install --upgrade pip")
        print(f"   {get_pip_command()} install -r requirements.txt")
        return False


def create_directories():
    """Create necessary directories"""
    print_step(5, "Creating Storage Directories")
    
    directories = [
        'storage/faces',
        'storage/unknown',
        'storage/snapshots',
        'storage/logs',
        'storage/temp',
        'storage/exports'
    ]
    
    for directory in directories:
        Path(directory).mkdir(parents=True, exist_ok=True)
        print(f"✅ Created: {directory}")


def import_schema():
    """Import database schema"""
    print_step(6, "Importing Database Schema")
    
    schema_file = Path('database/schema.sql')
    
    if not schema_file.exists():
        print(f"❌ Schema file not found: {schema_file}")
        return False
    
    try:
        # Read schema file
        with open(schema_file, 'r', encoding='utf-8') as f:
            schema = f.read()
        
        # Remove comments and DELIMITER statements (not supported by mysql-connector-python)
        lines = schema.split('\n')
        filtered_lines = []
        skip = False
        
        for line in lines:
            # Skip DELIMITER lines
            if line.strip().upper().startswith('DELIMITER'):
                skip = True
                continue
            if skip and line.strip() == '':
                skip = False
                continue
            if not skip:
                filtered_lines.append(line)
        
        schema = '\n'.join(filtered_lines)
        
        # Connect and execute
        conn = mysql.connector.connect(
            host='localhost',
            user='root',
            password='',
            database='face_recognition_db',
            port=3306
        )
        cursor = conn.cursor()
        
        # Execute schema (split by semicolon)
        errors = []
        for statement in schema.split(';'):
            statement = statement.strip()
            # Skip empty statements and comments
            if not statement or statement.startswith('--'):
                continue
            # Skip DELIMITER and procedure/trigger definitions (handled separately)
            if 'DELIMITER' in statement.upper() or 'CREATE PROCEDURE' in statement.upper() or 'CREATE TRIGGER' in statement.upper():
                continue
            
            try:
                cursor.execute(statement)
            except mysql.connector.Error as e:
                error_msg = str(e)
                # Ignore errors for existing objects and some common warnings
                if 'already exists' not in error_msg.lower() and 'duplicate' not in error_msg.lower():
                    if '1050' not in error_msg and '1060' not in error_msg:  # Table/column already exists
                        errors.append(f"   Warning: {error_msg[:100]}")
        
        conn.commit()
        cursor.close()
        conn.close()
        
        if errors:
            print("⚠️  Some warnings occurred (this is usually OK):")
            for err in errors[:5]:  # Show first 5 errors
                print(err)
            if len(errors) > 5:
                print(f"   ... and {len(errors) - 5} more warnings")
        
        print("✅ Database schema imported successfully")
        print("ℹ️  Note: Stored procedures can be added later using database/procedures.sql")
        return True
    except Exception as e:
        print(f"❌ Schema import failed: {e}")
        return False


def download_models():
    """Download InsightFace models (will be done on first run)"""
    print_step(7, "Model Download")
    print("ℹ️  InsightFace models will be downloaded automatically on first run")
    print("   This requires an internet connection and may take a few minutes")


def main():
    """Main setup function"""
    print("\n" + "="*60)
    print("Face Recognition System - Setup")
    print("="*60)
    
    steps = [
        ("Python Version", check_python_version),
        ("MySQL Connection", check_mysql_connection),
        ("Database Creation", create_database),
        ("Dependencies", install_dependencies),
        ("Directories", create_directories),
        ("Database Schema", import_schema),
        ("Models", download_models)
    ]
    
    failed_steps = []
    
    for step_name, step_func in steps:
        if not step_func():
            failed_steps.append(step_name)
    
    print("\n" + "="*60)
    if not failed_steps:
        print("✅ Setup completed successfully!")
        print("\nNext steps:")
        print("1. Activate virtual environment:")
        if sys.platform == 'win32':
            print("   venv\\Scripts\\activate")
        else:
            print("   source venv/bin/activate")
        print("2. Start the server:")
        print("   cd backend")
        print("   python run.py")
        print("3. Open browser: http://localhost:5000")
        print("4. Login with: admin / admin123")
        print("5. Change the default password!")
    else:
        print("❌ Setup completed with errors:")
        for step in failed_steps:
            print(f"   - {step}")
        print("\nPlease fix the errors and run setup again")
        if 'Dependencies' in failed_steps:
            print("\nTo install dependencies manually:")
            if sys.platform == 'win32':
                print("   venv\\Scripts\\pip install -r requirements.txt")
            else:
                print("   venv/bin/pip install -r requirements.txt")
    print("="*60 + "\n")


if __name__ == '__main__':
    main()

