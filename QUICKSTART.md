# Quick Start Guide for Cure Skin

## 🚀 Getting Started in 3 Steps

### Step 1: Setup Environment
```bash
# Run the setup script
chmod +x setup.sh
./setup.sh

# OR manually:
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### Step 2: Configure Database
```bash
# Copy environment file
cp .env.example .env

# Edit .env and add your MongoDB Atlas URI
# Get free MongoDB Atlas at: https://www.mongodb.com/cloud/atlas
```

### Step 3: Run Application
```bash
python app.py
```

Open: http://localhost:5000

---

## ✅ Verify Installation

Test your setup:
```bash
python -c "import flask, pymongo, numpy, cv2, PIL, sklearn; print('✅ All packages installed!')"
```

Check project structure:
```bash
ls -la
# Should show: app.py, requirements.txt, templates/, static/, ml/, db/
```

---

## 🎯 Quick Test Checklist

1. ✓ Homepage loads
2. ✓ Navigate to Skin Analysis
3. ✓ Upload an image
4. ✓ View analysis results
5. ✓ Check product recommendations
6. ✓ Test chatbot
7. ✓ Generate skincare routine

---

## 📞 Need Help?

- Ensure MongoDB Atlas is configured
- Check all dependencies are installed
- Verify Python 3.8+ is being used
- Review README.md for detailed troubleshooting
