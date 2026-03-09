"""
Setup script for ASL Classifier environment
Creates a Python 3.10 virtual environment and installs all dependencies
"""

import subprocess
import sys
import os
from pathlib import Path


def run_command(command, description):
    """Run a shell command and report results."""
    print(f"\n{'='*60}")
    print(f"{description}")
    print(f"{'='*60}")
    
    try:
        result = subprocess.run(command, shell=True, check=True, text=True)
        print(f"✓ {description} completed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ Error during {description}")
        print(f"Error: {e}")
        return False


def main():
    """Main setup function."""
    project_dir = Path(__file__).parent
    venv_path = project_dir / "venv"
    
    print("\n" + "="*60)
    print("ASL Classifier Environment Setup")
    print("="*60)
    
    # Check if venv already exists
    if venv_path.exists():
        response = input(f"\nVirtual environment already exists at {venv_path}\n"
                        "Do you want to recreate it? (y/n): ").strip().lower()
        if response != 'y':
            print("Using existing virtual environment...")
        else:
            print("Removing existing virtual environment...")
            import shutil
            shutil.rmtree(venv_path)
    
    # Create virtual environment
    print("\nStep 1: Creating Python 3.10 virtual environment...")
    if not venv_path.exists():
        setup_cmd = f'py -3.10 -m venv "{venv_path}"'
        if not run_command(setup_cmd, "Virtual environment creation"):
            print("\nError: Could not create virtual environment.")
            print("Make sure Python 3.10 is installed. You can install it from python.org")
            sys.exit(1)
    else:
        print(f"✓ Virtual environment already exists at {venv_path}")
    
    # Get the pip executable path based on OS
    if sys.platform == 'win32':
        pip_exe = venv_path / "Scripts" / "pip.exe"
        python_exe = venv_path / "Scripts" / "python.exe"
    else:
        pip_exe = venv_path / "bin" / "pip"
        python_exe = venv_path / "bin" / "python"
    
    # Upgrade pip
    print("\nStep 2: Upgrading pip...")
    upgrade_cmd = f'"{pip_exe}" install --upgrade pip setuptools wheel'
    run_command(upgrade_cmd, "Pip upgrade")
    
    # Install requirements
    print("\nStep 3: Installing dependencies...")
    requirements_file = project_dir / "requirements.txt"
    
    if requirements_file.exists():
        install_cmd = f'"{pip_exe}" install -r "{requirements_file}"'
        if not run_command(install_cmd, "Dependencies installation"):
            print("\nWarning: Some packages failed to install.")
            print("Attempting to install packages individually...")
            
            # Try installing key packages individually
            key_packages = [
                'numpy==1.24.3',
                'tensorflow==2.13.0',
                'keras==2.15.0',
                'opencv-python==4.8.0.74',
            ]
            
            for package in key_packages:
                print(f"\nInstalling {package}...")
                run_command(f'"{pip_exe}" install {package}', f"Install {package}")
    else:
        print("Warning: requirements.txt not found. Installing key packages manually...")
        packages = [
            'numpy==1.24.3',
            'tensorflow==2.13.0',
            'keras==2.15.0',
            'opencv-python==4.8.0.74',
            'gTTS==2.3.2',
            'playsound==1.2.2',
            'h5py==3.9.0',
            'scipy==1.11.2',
            'scikit-learn==1.3.0',
        ]
        
        for package in packages:
            print(f"\nInstalling {package}...")
            run_command(f'"{pip_exe}" install {package}', f"Install {package}")
    
    # Verify installation
    print("\nStep 4: Verifying installation...")
    verify_script = '''
import sys
packages = ['cv2', 'tensorflow', 'keras', 'numpy', 'gtts']
missing = []
for pkg in packages:
    try:
        __import__(pkg)
        print(f"✓ {pkg}")
    except ImportError:
        print(f"✗ {pkg}")
        missing.append(pkg)

if missing:
    print(f"\\nMissing packages: {', '.join(missing)}")
    sys.exit(1)
else:
    print("\\n✓ All packages verified successfully!")
    sys.exit(0)
'''
    
    verify_cmd = f'"{python_exe}" -c "{verify_script}"'
    success = run_command(verify_cmd, "Dependency verification")
    
    if not success:
        print("\nSome dependencies are still missing.")
        print("Please ensure you have Python 3.10 installed and try again.")
        sys.exit(1)
    
    # Create activation script
    print("\n" + "="*60)
    print("Setup completed successfully!")
    print("="*60)
    print(f"\nVirtual environment created at: {venv_path}")
    print("\nTo activate the environment:")
    
    if sys.platform == 'win32':
        activate_cmd = f'{venv_path}\\Scripts\\activate'
        run_cmd = f'{python_exe} asl_classifier.py'
        print(f"  Command: {activate_cmd}")
    else:
        activate_cmd = f'source {venv_path}/bin/activate'
        run_cmd = f'{python_exe} asl_classifier.py'
        print(f"  Command: {activate_cmd}")
    
    print(f"\nTo run the ASL classifier:")
    print(f"  {run_cmd}")
    
    print("\nOr run directly without activation:")
    if sys.platform == 'win32':
        print(f"  {venv_path}\\Scripts\\python.exe asl_classifier.py")
    else:
        print(f"  {venv_path}/bin/python asl_classifier.py")
    

if __name__ == '__main__':
    main()
