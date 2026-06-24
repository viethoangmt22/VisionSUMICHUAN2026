# -*- mode: python ; coding: utf-8 -*-
# ============================================================================
# PyInstaller Spec File - VisionAI Batch Detect Folder
# ============================================================================
# Build:
#   pyinstaller batch_detect_folder.spec
#
# Output (one-folder):
#   dist/BatchDetectFolder/BatchDetectFolder.exe
# ============================================================================

from PyInstaller.utils.hooks import collect_data_files

block_cipher = None

# ============================================================================
# Hidden imports for local modules
# ============================================================================
modules_hiddenimports = [
    'modules.csv_loader',
    'modules.camera_selector',
    'modules.image_watcher',
    'modules.roi_manager',
    'modules.model_manager',
    'modules.detector',
    'modules.comparator',
    'modules.result_manager',
    'modules.result_visualizer',
    'modules.camera_config_loader',
    'modules.result_gui',
    'modules.com_output',
    'modules.com_input',
    'modules.config_loader',
]

# ============================================================================
# Hidden imports for external libraries
# ============================================================================
external_hiddenimports = [
    # OpenCV
    'cv2',
    'cv2.cv2',
    'numpy',
    'numpy.core',
    'numpy.core._multiarray_umath',

    # Ultralytics YOLO
    'ultralytics',
    'ultralytics.models',
    'ultralytics.models.yolo',
    'ultralytics.models.yolo.detect',
    'ultralytics.engine',
    'ultralytics.engine.predictor',
    'ultralytics.utils',
    'ultralytics.nn',
    'ultralytics.nn.modules',
    'ultralytics.nn.tasks',

    # PyTorch
    'torch',
    'torch.nn',
    'torch.nn.functional',
    'torchvision',
    'torchvision.models',

    # YAML
    'yaml',

    # Standard libs commonly used at runtime
    'datetime',
    'pathlib',
    'logging',
    'csv',
    'json',
    'time',
    'glob',
]

all_hiddenimports = modules_hiddenimports + external_hiddenimports

# ============================================================================
# Data files
# ============================================================================
datas = [
    ('config', 'config'),
    ('models', 'models'),
    ('images', 'images'),
    ('output', 'output'),
]

# Include ultralytics packaged data (if available)
try:
    datas += collect_data_files('ultralytics')
except Exception:
    pass

binaries = []

# ============================================================================
# Analysis
# ============================================================================
a = Analysis(
    ['batch_detect_folder.py'],
    pathex=[],
    binaries=binaries,
    datas=datas,
    hiddenimports=all_hiddenimports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[
        'matplotlib',
        'scipy',
        'pandas',
        'IPython',
        'notebook',
        'jupyter',
    ],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(
    a.pure,
    a.zipped_data,
    cipher=block_cipher
)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name='BatchDetectFolder',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=True,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=None,
)

coll = COLLECT(
    exe,
    a.binaries,
    a.zipfiles,
    a.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name='BatchDetectFolderV2.1',
)
