# Quick Start Guide - Step by Step

## 🎯 Goal: Get Backend Running with Python 3.11 + C++ Build Tools

---

## STEP 1: Install Python 3.11 ⏱️ 5 minutes

1. **Download:**
   - Go to: https://www.python.org/downloads/release/python-31111/
   - Click: **"Windows installer (64-bit)"**

2. **Install:**
   - Run the downloaded `.exe` file
   - ✅ **CHECK:** "Add Python to PATH" (at bottom)
   - Click "Install Now"
   - Wait for completion

3. **Verify:**
   ```powershell
   python --version
   ```
   Should show: `Python 3.11.x`

---

## STEP 2: Install C++ Build Tools ⏱️ 15-30 minutes

1. **Download:**
   - Go to: https://visualstudio.microsoft.com/visual-cpp-build-tools/
   - Click: **"Download Build Tools"**

2. **Install:**
   - Run `vs_buildtools.exe`
   - Wait for installer to load
   - Select: **"Desktop development with C++"** ✅
   - Click "Install"
   - **Wait** (this takes 10-30 minutes)
   - Click "Restart" when done

3. **Verify:**
   ```powershell
   where cl
   ```
   Should show a path to `cl.exe`

---

## STEP 3: Set Up Backend ⏱️ 10 minutes

### Option A: Use Helper Script (Easiest)

```powershell
cd "D:\My Projects\Company RAG chatbot 01\backend"
.\INSTALL_SCRIPT.ps1
```

The script will:
- ✅ Check Python 3.11
- ✅ Check C++ Build Tools
- ✅ Create/update virtual environment
- ✅ Guide you through setup

### Option B: Manual Setup

```powershell
# 1. Navigate to backend folder
cd "D:\My Projects\Company RAG chatbot 01\backend"

# 2. Delete old venv (if exists)
Remove-Item -Recurse -Force venv -ErrorAction SilentlyContinue

# 3. Create new venv with Python 3.11
python -m venv venv

# 4. Activate venv
.\venv\Scripts\Activate.ps1

# 5. Verify Python version
python --version
# Should show: Python 3.11.x

# 6. Upgrade pip
python -m pip install --upgrade pip

# 7. Install all packages
pip install -r requirements.txt
# This will take 5-15 minutes (downloading models)

# 8. Create .env file (if not exists)
# Create file: backend/.env
# Add: GOOGLE_API_KEY=your_key_here
```

---

## STEP 4: Run the Server ⏱️ 1 minute

```powershell
# Make sure venv is activated
.\venv\Scripts\Activate.ps1

# Run server
python -m uvicorn app.main:app --reload
```

You should see:
```
INFO:     Uvicorn running on http://127.0.0.1:8000
INFO:     Application startup complete.
```

**Test it:** Open browser → http://127.0.0.1:8000/

---

## ✅ Success Checklist

- [ ] Python 3.11 installed and verified
- [ ] C++ Build Tools installed and verified
- [ ] Virtual environment created with Python 3.11
- [ ] All packages installed (no errors)
- [ ] Server starts without errors
- [ ] Health check works (http://127.0.0.1:8000/)

---

## 🆘 Troubleshooting

### "python --version" shows 3.14
**Fix:** Use full path to Python 3.11:
```powershell
# Find Python 3.11
Get-ChildItem "C:\Users\$env:USERNAME\AppData\Local\Programs\Python" -Recurse -Filter "python.exe"

# Use the path found above
C:\Users\...\Python311\python.exe -m venv venv
```

### "cl.exe not found"
**Fix:** Restart computer after installing Build Tools

### Packages fail to install
**Fix:** Make sure:
1. C++ Build Tools are installed
2. Computer was restarted after installing Build Tools
3. Virtual environment is activated
4. You're using Python 3.11

### "Permission denied"
**Fix:** Run PowerShell as Administrator

---

## 📝 Notes

- **Python 3.11** is more stable than 3.14 for this project
- **C++ Build Tools** are required for `chromadb` and `sentence-transformers`
- **Virtual environment** keeps dependencies isolated
- **First install** takes time (downloading AI models)

---

## 🎉 You're Done!

Your backend is now ready. Next:
1. Set up frontend (if needed)
2. Add your Google API key to `.env`
3. Start building! 🚀
