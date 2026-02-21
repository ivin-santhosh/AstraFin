# AstraFin Installation Guide for Anaconda Users

## 🐍 You're Using Anaconda Python!

The terminal output shows you're using **Anaconda Python 3.12.7**, which is excellent! However, Anaconda has a different package management system than standard Python.

## ✅ Quick Fix (Choose ONE method)

### **Method 1: Automatic Installation (RECOMMENDED)**

Simply run this batch file:
```bash
install_dependencies.bat
```

This will automatically detect your Anaconda environment and install all required packages.

### **Method 2: Manual Installation via pip**

Since you have Anaconda, use `python -m pip` instead of just `pip`:

```bash
python -m pip install passlib bcrypt matplotlib numpy
```

**Why this works:**
- `python -m pip` uses the pip module from your Python installation
- Regular `pip` command might not be in your PATH in Anaconda
- This ensures packages go to the correct Python environment

### **Method 3: Using Smart Launcher**

Just run the application directly:
```bash
python launcher.py
```

The launcher will automatically detect missing packages and install them for you!

## 📊 What Was Wrong?

### Problem Analysis:
```
PS> pip install -r requirements.txt
pip : The term 'pip' is not recognized...
```

**Root Cause:** Anaconda doesn't add `pip` to Windows PATH by default. It expects you to use either:
1. `python -m pip` command
2. `conda install` command  
3. Anaconda Navigator GUI

### Your Environment Details:
- ✅ Python: 3.12.7 (Anaconda)
- ✅ Kivy: 2.3.0 (Already installed)
- ✅ KivyMD: 1.1.1 (Already installed)
- ❌ passlib: Not installed (CRITICAL)
- ❌ bcrypt: Not installed (CRITICAL)
- ❓ matplotlib: Unknown status

## 🚀 Installation Steps

### Step 1: Install Missing Packages

Open PowerShell in the AstraFin folder and run:

```powershell
python -m pip install passlib bcrypt matplotlib numpy
```

**Expected Output:**
```
Collecting passlib
  Downloading passlib-1.7.4-py2.py3-none-any.whl
Collecting bcrypt
  Downloading bcrypt-4.1.2-cp312-cp312-win_amd64.whl
...
Successfully installed passlib-1.7.4 bcrypt-4.1.2 matplotlib-3.8.2 numpy-1.26.3
```

### Step 2: Verify Installation

```powershell
python -c "import passlib; import bcrypt; import matplotlib; print('✓ All dependencies installed!')"
```

**Expected Output:**
```
✓ All dependencies installed!
```

### Step 3: Launch AstraFin

```powershell
python launcher.py
```

Or double-click:
```
run_app.bat
```

## 🔧 Alternative: Use Conda (If Above Fails)

If pip installation fails, try conda:

```powershell
conda install -c conda-forge passlib bcrypt matplotlib numpy
```

## 🆘 Troubleshooting

### Issue: "Permission Denied"
**Solution:** Run PowerShell as Administrator

### Issue: "pip not found even with python -m pip"
**Solution:** Repair Anaconda installation:
```powershell
conda install pip
```

### Issue: "Package conflicts"
**Solution:** Create a fresh conda environment:
```powershell
conda create -n astrafin python=3.12
conda activate astrafin
python -m pip install passlib bcrypt matplotlib numpy kivymd
```

## 🎯 Quick Command Summary

```powershell
# In AstraFin folder:

# Install dependencies
python -m pip install passlib bcrypt matplotlib numpy

# Verify installation
python dependency_manager.py

# Launch application
python launcher.py
```

## 📝 Why We Created Smart Installation

Your situation is common! Many users have:
- Anaconda instead of standard Python
- Missing PATH variables
- Mixed environments

**Our Solution:**
1. `dependency_manager.py` - Auto-detects environment
2. `launcher.py` - Auto-installs missing packages
3. `install_dependencies.bat` - One-click installation

These tools make AstraFin work regardless of your Python setup!

## ✅ Next Steps

1. Run: `python -m pip install passlib bcrypt matplotlib numpy`
2. Run: `python launcher.py`
3. Enjoy AstraFin! 🎉

---

**Need Help?** Check `dependency_install.log` after running the installer for detailed diagnostics.

