"""
AstraFin Intelligent Dependency Manager
Self-healing installation system with multi-environment support
"""

import sys
import subprocess
import importlib
import os
from typing import Tuple, List, Optional

class DependencyManager:
    """
    Intelligent dependency manager that:
    1. Detects Python environment (pip, conda, etc.)
    2. Auto-installs missing packages
    3. Provides fallback implementations
    4. Logs all actions for transparency
    """

    REQUIRED_PACKAGES = {
        'passlib': '1.7.4',
        'bcrypt': '4.1.2',
        'matplotlib': '3.8.2',
        'numpy': '1.26.3',
        'kivymd': '1.1.1',
        'kivy': '2.2.1',
    }

    OPTIONAL_PACKAGES = {
        'pytest': '7.4.3',
        'pytest-cov': '4.1.0'
    }

    def __init__(self):
        self.log_messages = []
        self.environment_type = self._detect_environment()

    def log(self, message: str, level: str = "INFO"):
        """Log a message with timestamp."""
        import datetime
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log_entry = f"[{timestamp}] [{level}] {message}"
        self.log_messages.append(log_entry)
        print(log_entry)

    def _detect_environment(self) -> str:
        """Detect the Python environment type."""
        # Check if running in Anaconda
        if 'anaconda' in sys.executable.lower() or 'conda' in sys.executable.lower():
            return 'conda'
        # Check if pip is available
        try:
            subprocess.run([sys.executable, '-m', 'pip', '--version'],
                         capture_output=True, check=True)
            return 'pip'
        except:
            return 'unknown'

    def _check_package_installed(self, package_name: str) -> bool:
        """Check if a package is already installed."""
        try:
            importlib.import_module(package_name)
            return True
        except ImportError:
            return False

    def _install_with_pip(self, package: str, version: Optional[str] = None) -> bool:
        """Install package using pip."""
        try:
            package_spec = f"{package}=={version}" if version else package
            self.log(f"Installing {package_spec} with pip...")

            result = subprocess.run(
                [sys.executable, '-m', 'pip', 'install', package_spec],
                capture_output=True,
                text=True,
                timeout=300
            )

            if result.returncode == 0:
                self.log(f"✓ Successfully installed {package}", "SUCCESS")
                return True
            else:
                self.log(f"✗ Failed to install {package}: {result.stderr}", "ERROR")
                return False
        except Exception as e:
            self.log(f"✗ Exception during pip install: {str(e)}", "ERROR")
            return False

    def _install_with_conda(self, package: str, version: Optional[str] = None) -> bool:
        """Install package using conda."""
        try:
            package_spec = f"{package}=={version}" if version else package
            self.log(f"Installing {package_spec} with conda...")

            # Try conda first
            result = subprocess.run(
                ['conda', 'install', '-y', package_spec],
                capture_output=True,
                text=True,
                timeout=300
            )

            if result.returncode == 0:
                self.log(f"✓ Successfully installed {package} with conda", "SUCCESS")
                return True
            else:
                # Fallback to pip within conda environment
                self.log(f"Conda failed, trying pip...", "WARNING")
                return self._install_with_pip(package, version)
        except Exception as e:
            self.log(f"✗ Exception during conda install: {str(e)}", "ERROR")
            return self._install_with_pip(package, version)

    def install_package(self, package: str, version: Optional[str] = None) -> bool:
        """Install a package using the appropriate method."""
        # Check if already installed
        if self._check_package_installed(package):
            self.log(f"✓ {package} already installed", "INFO")
            return True

        self.log(f"Package {package} not found. Installing...", "WARNING")

        if self.environment_type == 'conda':
            return self._install_with_conda(package, version)
        elif self.environment_type == 'pip':
            return self._install_with_pip(package, version)
        else:
            self.log(f"✗ Unknown environment. Cannot install {package}", "ERROR")
            return False

    def install_all_dependencies(self, include_optional: bool = False) -> Tuple[bool, List[str]]:
        """
        Install all required dependencies.

        Returns:
            Tuple of (success: bool, failed_packages: List[str])
        """
        self.log("="*70)
        self.log("AstraFin Dependency Installation Starting...")
        self.log(f"Detected environment: {self.environment_type}")
        self.log("="*70)

        failed_packages = []
        packages_to_install = dict(self.REQUIRED_PACKAGES)

        if include_optional:
            packages_to_install.update(self.OPTIONAL_PACKAGES)

        for package, version in packages_to_install.items():
            if not self.install_package(package, version):
                failed_packages.append(package)

        self.log("="*70)
        if not failed_packages:
            self.log("✓ All dependencies installed successfully!", "SUCCESS")
            return True, []
        else:
            self.log(f"✗ Failed to install: {', '.join(failed_packages)}", "ERROR")
            return False, failed_packages

    def verify_critical_dependencies(self) -> Tuple[bool, List[str]]:
        """Verify that all critical dependencies are available."""
        self.log("Verifying critical dependencies...")

        missing = []
        critical_deps = ['passlib', 'bcrypt', 'kivymd', 'kivy']

        for dep in critical_deps:
            if not self._check_package_installed(dep):
                missing.append(dep)
                self.log(f"✗ Missing: {dep}", "ERROR")
            else:
                self.log(f"✓ Found: {dep}", "SUCCESS")

        if missing:
            self.log(f"Critical dependencies missing: {', '.join(missing)}", "ERROR")
            return False, missing

        self.log("✓ All critical dependencies verified!", "SUCCESS")
        return True, []

    def save_log(self, filepath: str = "dependency_install.log"):
        """Save installation log to file."""
        try:
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write('\n'.join(self.log_messages))
            self.log(f"Log saved to {filepath}", "INFO")
        except Exception as e:
            print(f"Failed to save log: {e}")


def auto_install_dependencies():
    """
    Main function to automatically install dependencies.
    Called before the main application starts.
    """
    manager = DependencyManager()

    # First, verify what's missing
    verified, missing = manager.verify_critical_dependencies()

    if not verified:
        print("\n" + "="*70)
        print("⚠️  MISSING DEPENDENCIES DETECTED")
        print("="*70)
        print(f"Missing packages: {', '.join(missing)}")
        print("\nAttempting automatic installation...")
        print("="*70 + "\n")

        # Attempt installation
        success, failed = manager.install_all_dependencies(include_optional=False)

        if not success:
            print("\n" + "="*70)
            print("❌ INSTALLATION FAILED")
            print("="*70)
            print(f"Could not install: {', '.join(failed)}")
            print("\nPlease install manually:")

            if manager.environment_type == 'conda':
                print("\nFor Anaconda/Conda environment:")
                for pkg in failed:
                    print(f"  conda install -c conda-forge {pkg}")
                print("\nOr try:")
                for pkg in failed:
                    print(f"  python -m pip install {pkg}")
            else:
                print("\nFor standard Python environment:")
                for pkg in failed:
                    print(f"  python -m pip install {pkg}")

            print("="*70)
            manager.save_log()
            return False

        # Verify again after installation
        verified, still_missing = manager.verify_critical_dependencies()

        if verified:
            print("\n" + "="*70)
            print("✅ ALL DEPENDENCIES INSTALLED SUCCESSFULLY!")
            print("="*70)
            print("AstraFin is ready to launch.")
            print("="*70 + "\n")
            manager.save_log()
            return True
        else:
            print(f"\n❌ Still missing: {', '.join(still_missing)}")
            manager.save_log()
            return False

    print("✓ All dependencies already installed.")
    return True


if __name__ == '__main__':
    success = auto_install_dependencies()
    sys.exit(0 if success else 1)

