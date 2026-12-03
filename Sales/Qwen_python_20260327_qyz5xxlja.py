import os
import sys
import shutil
import tempfile
import logging
from pathlib import Path
from datetime import datetime
from typing import List, Tuple, Dict
from pptx import Presentation

# Configure logging with file and console output
log_dir = Path(tempfile.gettempdir()) / "pptx_batch_logs"
log_dir.mkdir(exist_ok=True)
log_file = log_dir / f"batch_process_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log"

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler(sys.stdout),
        logging.FileHandler(log_file, encoding='utf-8')
    ]
)
logger = logging.getLogger(__name__)

class BatchStats:
    def __init__(self):
        self.processed = 0
        self.failed = 0
        self.skipped = 0
        self.total_slides = 0
        self.failures: List[Dict] = []

    def record_success(self, filename: str, slide_count: int):
        self.processed += 1
        self.total_slides += slide_count
        logger.info(f"✓ {filename}: {slide_count} slides extracted")

    def record_failure(self, filename: str, error: str):
        self.failed += 1
        self.failures.append({"file": filename, "error": error})
        logger.error(f"✗ {filename}: {error}")

    def record_skip(self, filename: str, reason: str):
        self.skipped += 1
        logger.info(f"⊘ {filename}: {reason}")

    def summary(self) -> str:
        return (
            f"\n=== Batch Summary ===\n"
            f"Processed: {self.processed}\n"
            f"Failed: {self.failed}\n"
            f"Skipped: {self.skipped}\n"
            f"Total Slides: {self.total_slides}\n"
        )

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
        usage = shutil.disk_usage(str(path))
        available_mb = usage.free / (1024 * 1024)
        if available_mb < required_mb:
            logger.error(f"Insufficient disk space. Available: {available_mb:.2f}MB, Required: {required_mb:.2f}MB")
            return False
        return True
    except Exception as e:
        logger.warning(f"Could not verify disk space: {e}")
        return True

def get_presentation_info(source: Path) -> Tuple[int, float]:
    """Extract slide count and file size without full processing."""