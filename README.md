# GESTARA AI - Indian Sign Language Interpreter & Accessibility Toolkit

**Gestara AI** is an accessibility-first Indian Sign Language (ISL) interpreter system. It features real-time Sign-to-Text conversion via computer vision (MediaPipe & TensorFlow), Text-to-Sign translation via dictionary mapping, and a suite of responsive, user-configurable accessibility tools.

---

## 🚀 Key Features

### 1. 🎥 Real-time Sign-to-Text (ISL Recognition)
- **Computer Vision & Deep Learning**: Tracks two-handed gestures through MediaPipe Hand Landmarkers (`hand_landmarker.task`) and predicts alphabet/numbers (A-Z, 1-9) using a custom TensorFlow model (`model.h5`).
- **Intelligent Autocomplete & Autocorrect**: As you sign, the system continuously cross-references typed letters against a dictionary, offering real-time suggestions and spell corrections (powered by `difflib.get_close_matches`).
- **Full Control Panel**: Easy controls to manually add letters, add spaces, delete characters, or clear the workspace.

### 2. ✍️ Text-to-Sign Translation
- **Greedy Phrase Parsing**: Intelligently translates English text into ISL. It scans for multi-word phrases (e.g., `"good morning"`, `"what is your name"`) before individual words to produce a naturally sequenced translation.
- **Dynamic Vocabulary Directory**: Dynamically queries the backend to present quick-add vocabulary tags. Shows animated signs using a custom visual gallery of 61 high-quality sign GIFs.

### 3. ♿ Accessibility-First Design
- **High Contrast Toggle**: Quick adjustment for visual clarity (accessible via shortcut `c`).
- **Font Scaling**: Instantly increase or decrease font size (shortcuts `+` and `-`).
- **Reduced Motion**: Disables CSS transitions and animation loops for sensitive users (shortcut `m`).
- **Skip Navigation Link**: Allows keyboard & screen-reader users to jump directly to the main content area.

---

## 🛠️ Project Structure

```
Gestara-AI/
├── gifs/                  # Gallery of 61 ISL sign animated GIFs (e.g., Bear, Hello, Thank+you)
├── gestara_backend.py     # Complete Flask API Backend (Sign prediction, autocomplete, text-to-sign)
├── requirements.txt       # Python dependencies (Flask, MediaPipe, TensorFlow, OpenCV, etc.)
├── index.html             # Homepage
├── recognition.html       # Real-Time Sign-to-Text translation UI
├── text_to_sign.html      # Text-to-Sign translation UI
├── contact.html           # Simple mock contact page
├── styles.css             # Unified accessible styling sheet (contrast options, typography, keyframes)
├── script.js              # Accessibility settings (font scaling, contrast modes, keyboard controls)
├── isl-app.js             # Client-side API integration class for ISL recognition
├── model.h5               # Trained Keras model for letter recognition
├── hand_landmarker.task   # MediaPipe Hand Landmark tracking asset
├── word_videos.json       # Generated dictionary pointing to GIFs
├── word_gifs.json         # Duplicate mapping file for backward compatibility
└── create_test_videos.py  # Automation script to rebuild mappings from gifs/ directory
```

---

## 🚦 Getting Started

### 📋 Prerequisites
Ensure you have **Python 3.8 - 3.11** installed on your system (Python 3.10 is recommended).

### 🔧 Installation

1. **Clone the Repository**:
   ```bash
   git clone https://github.com/AdityaKrishnamurthy/Gestara-AI.git
   cd Gestara-AI
   ```

2. **Create and Activate a Virtual Environment**:
   - **Windows (PowerShell)**:
     ```powershell
     python -m venv .venv
     .venv\Scripts\Activate.ps1
     ```
   - **macOS/Linux**:
     ```bash
     python3 -m venv .venv
     source .venv/bin/activate
     ```

3. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Regenerate Mappings (Optional)**:
   If you add new GIFs to the `gifs/` folder, run the mapping generation script:
   ```bash
   python create_test_videos.py
   ```

---

## 🏃 Running the Application

### 1. Start the Flask Backend Server
Run the backend server, which loads the TensorFlow model and MediaPipe landmarker:
```bash
python gestara_backend.py
```
The backend starts on `http://localhost:5000`. You should see `[OK] System Ready!` in the terminal log.

### 2. Launch the Web Interface
Since the frontend consists of static HTML/JS files, you can open `index.html` directly in any modern web browser or serve it locally.

- **Option A: Serve via Python Simple HTTP Server** (Recommended to prevent CORS or browser security issues with local file URLs):
  ```bash
  python -m http.server 8000
  ```
  Then, open `http://localhost:8000` in your web browser.

- **Option B**: Double-click `index.html` to open it as a local file.

---

## 🎹 Keyboard Shortcuts

| Shortcut | Action | Description |
|---|---|---|
| `c` | Toggle Contrast | Switch between standard light mode and high-contrast dark mode |
| `+` | Increase Font Size | Increment layout scale up to 140% |
| `-` | Decrease Font Size | Decrement layout scale down to 85% |
| `m` | Toggle Motion | Enable/Disable smooth CSS animations |
| `Space` | Add Letter | Commits the currently predicted letter to the active word |
| `Backspace` | Delete | Backspaces the last character of the current word or sentence |
| `Enter` | Commit Word | Inserts a space and moves to the next word |