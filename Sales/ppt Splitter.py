import os
import sys
import shutil
import tempfile
import logging
from pathlib import Path
from pptx import Presentation

# Configure logging for observability
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[logging.StreamHandler(sys.stdout)]
)
logger = logging.getLogger(__name__)

def sanitize_folder_name(name: str) -> str:
    """Remove characters unsafe for filesystem directories."""
    safe_chars = []
    for c in name:
        if c.isalnum() or c in (' ', '-', '_'):
            safe_chars.append(c)
        elif c == '.':
            safe_chars.append('_')
    return "".join(safe_chars).rstrip()

def check_disk_space(path: Path, required_mb: float) -> bool:
    """Verify sufficient disk space exists at the target location."""
    try:
        usage = shutil.disk_usage(str(path.parent))
        available_mb = usage.free / (1024 * 1024)
        if available_mb < required_mb:
            logger.error(f"Insufficient disk space. Available: {available_mb:.2f}MB, Required: {required_mb:.2f}MB")
            return False
        return True
    except Exception as e:
        logger.warning(f"Could not verify disk space: {e}")
        return True

def split_presentation_robust(source_path: str):
    source = Path(source_path).resolve()
    
    if not source.exists():
        logger.error(f"Source file not found: {source}")
        sys.exit(1)

    if source.suffix.lower() not in ['.pptx', '.pptm']:
        logger.error("Invalid file type. Only .pptx or .pptm supported.")
        sys.e