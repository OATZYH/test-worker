## Build a single executable with PyInstaller (Windows and macOS) update

Use PyInstaller to bundle this project into a single binary named `worker_service`.

### Prerequisites
- **Python 3.9+** installed and available in PATH
- Recommend a clean virtual environment for reproducible builds

### Important
- PyInstaller does not cross-compile. Build on each OS you target:
  - Build on Windows to get a Windows `.exe`
  - Build on macOS to get a macOS binary

### Setup (optional but recommended)
Create and activate a virtual environment, then install dependencies and PyInstaller.

Using uv (alternative)
```bash
uv sync
uv run pyinstaller --onefile main.py --name worker_service
```

macOS / Linux
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt  # if you have one
pip install pyinstaller
```

Windows (PowerShell)
```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt  # if you have one
pip install pyinstaller
```

### Build command (both OS)
Run from the repository root:

```bash
pyinstaller --onefile main.py --name worker_service
```

This produces the executable at:
- `dist/worker_service` on macOS/Linux
- `dist/worker_service.exe` on Windows

### Run the built executable
macOS / Linux
```bash
./dist/worker_service --help
```

Windows
```powershell
./dist/worker_service.exe --help
```

### Clean previous builds
```bash
rm -rf build dist *.spec
```

### Common tips
- If your app needs extra files (configs, templates, etc.), add `--add-data`:
  - macOS/Linux: `--add-data "path/from:target/dir"`
  - Windows: `--add-data "path\\from;target/dir"`
- For console-less Windows apps, add `--noconsole`.
- If antivirus flags the binary, consider rebuilding without compression or with a fresh venv.
- On macOS, for distribution outside your machine you may need to codesign/notarize.

### Reproducible builds (optional)
If you use `pyproject.toml` and `uv.lock`, you can install exactly locked deps with `uv`:
```bash
pip install uv
uv sync
uv run pyinstaller --onefile main.py --name worker_service
```


