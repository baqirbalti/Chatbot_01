# Complete Setup Guide - Python 3.11 + C++ Build Tools

## Overview
This guide will help you:
1. ✅ Install Python 3.11 (more stable than 3.14)
2. ✅ Install Microsoft Visual C++ Build Tools
3. ✅ Set up a fresh virtual environment
4. ✅ Install all backend dependencies
5. ✅ Run the backend server

---

## PART 1: Install Python 3.11

### Step 1: Download Python 3.11
1. Go to: https://www.python.org/downloads/release/python-31111/
2. Scroll down to "Files" section
3. Download: **Windows installer (64-bit)** - `python-3.11.11-amd64.exe`

### Step 2: Install Python 3.11
1. Run the installer
2. ✅ **IMPORTANT:** Check "Add Python to PATH" at the bottom
3. Click "Install Now"
4. Wait for installation to complete
5. Click "Close"

### Step 3: Verify Python 3.11 Installation
Open PowerShell and run:
```powershell
python --version
```
You should see: `Python 3.11.11` (or similar 3.11.x version)

**If you see Python 3.14:**
- Python 3.11 might not be in PATH
- We'll use the full path to Python 3.11 instead

---

## PART 2: Install Microsoft Visual C++ Build Tools

### Step 1: Download Build Tools
1. Go to: https://visualstudio.microsoft.com/visual-cpp-build-tools/
2. Click **"Download Build Tools"**
3. Save the installer (usually `vs_buildtools.exe`)

### Step 2: Install Build Tools
1. Run `vs_buildtools.exe`
2. If prompted, click "Continue"
3. Wait for installer to load
4. In the "Workloads" tab, select:
   - ✅ **"Desktop development with C++"**
5. On the right side, make sure these are checked:
   - ✅ MSVC v143 - VS 2022 C++ x64/x86 build tools
   - ✅ Windows 11 SDK (or Windows 10 SDK)
   - ✅ C++ CMake tools for Windows
6. Click **"Install"**
7. Wait for installation (this may take 10-30 minutes)
8. Click **"Restart"** when prompted

### Step 3: Verify Installation
After restart, open PowerShell and run:
```powershell
where cl
```
You should see a path like: `C:\Program Files\Microsoft Visual Studio\2022\BuildTools\VC\Tools\MSVC\...\cl.exe`

---

## PART 3: Set Up Backend with Python 3.11

### Step 1: Find Python 3.11 Path
```powershell
# Check if Python 3.11 is in PATH
python --version

# If it shows 3.14, find Python 3.11 manually
# Usually located at: C:\Users\YourName\AppData\Local\Programs\Python\Python311\python.exe
# Or: C:\Python311\python.exe
```

### Step 2: Remove Old Virtual Environment
```powershell
cd "D:\My Projects\Company RAG chatbot 01\backend"
# Delete the old venv folder
Remove-Item -Recurse -Force venv
```

### Step 3: Create New Virtual Environment with Python 3.11
```powershell
# Option A: If Python 3.11 is in PATH
python -m venv venv

# Option B: If Python 3.11 is NOT in PATH, use full path
# Replace the path with your actual Python 3.11 path
C:\Users\baqir\AppData\Local\Programs\Python\Python311\python.exe -m venv venv
```

### Step 4: Activate Virtual Environment
```powershell
.\venv\Scripts\Activate.ps1
```

### Step 5: Verify Python Version in Venv
```powershell
python --version
# Should show: Python 3.11.x
```

### Step 6: Upgrade pip
```powershell
python -m pip install --upgrade pip
```

### Step 7: Install All Dependencies
```powershell
pip install -r requirements.txt
```

This will now work because:
- ✅ Python 3.11 has better package support
- ✅ C++ Build Tools are installed (for chromadb and sentence-transformers)

### Step 8: Create .env File
Create `backend/.env` file:
```
GOOGLE_API_KEY=your_google_api_key_here
```

### Step 9: Test the Server
```powershell
python -m uvicorn app.main:app --reload
```

You should see:
```
INFO:     Uvicorn running on http://127.0.0.1:8000
```

---

## Troubleshooting

### Issue: "python --version" still shows 3.14
**Solution:** Use full path to Python 3.11 when creating venv
```powershell
# Find Python 3.11
Get-ChildItem "C:\Users\$env:USERNAME\AppData\Local\Programs\Python" -Recurse -Filter "python.exe" | Where-Object { $_.VersionInfo.FileVersion -like "3.11*" }

# Use the full path found above
```

### Issue: "cl.exe not found" during pip install
**Solution:** Restart PowerShell/Computer after installing Build Tools

### Issue: "Permission denied" when installing packages
**Solution:** Run PowerShell as Administrator

### Issue: Packages still fail to install
**Solution:** Try installing one by one:
```powershell
pip install fastapi
pip install uvicorn
pip install python-dotenv
pip install python-multipart
pip install pypdf
pip install python-docx
pip install sentence-transformers
pip install chromadb
pip install google-generativeai
pip install groq
pip install requests
pip install numpy
```

---

## Quick Reference Commands

```powershell
# Navigate to backend
cd "D:\My Projects\Company RAG chatbot 01\backend"

# Activate venv
.\venv\Scripts\Activate.ps1

# Install packages
pip install -r requirements.txt

# Run server
python -m uvicorn app.main:app --reload

# Deactivate venv (when done)
deactivate
```

---

## Next Steps After Setup

1. ✅ Backend should be running on http://127.0.0.1:8000
2. ✅ Test health endpoint: http://127.0.0.1:8000/
3. ✅ Set up frontend (if needed)
4. ✅ Add your Google API key to `.env` file

---

## Summary

✅ **Python 3.11** - More stable, better package support
✅ **C++ Build Tools** - Required for chromadb and sentence-transformers
✅ **Virtual Environment** - Isolated Python environment
✅ **All Dependencies** - Ready to run RAG chatbot

Your backend is now ready! 🚀
