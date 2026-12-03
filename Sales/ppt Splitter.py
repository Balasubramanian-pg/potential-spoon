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
        sys.exit(1)

    # Determine target directory (same folder as source)
    target_dir = source.parent / sanitize_folder_name(source.stem)
    
    # Estimate space requirement (Source Size * Slide Count)
    # This is a rough upper bound for the copy-and-prune strategy
    try:
        source_size_mb = source.stat().st_size / (1024 * 1024)
        prs_check = Presentation(source)
        slide_count = len(prs_check.slides)
        estimated_space_mb = source_size_mb * slide_count
        logger.info(f"Source size: {source_size_mb:.2f}MB, Slides: {slide_count}, Est. Space: {estimated_space_mb:.2f}MB")
        
        if not check_disk_space(target_dir, estimated_space_mb):
            sys.exit(1)
    except Exception as e:
        logger.error(f"Failed to analyze source file: {e}")
        sys.exit(1)

    # Create target directory
    try:
        if target_dir.exists():
            logger.warning(f"Target directory exists. Overwriting: {target_dir}")
            shutil.rmtree(target_dir)
        target_dir.mkdir(parents=True, exist_ok=True)
    except PermissionError:
        logger.error(f"Permission denied creating directory: {target_dir}")
        sys.exit(1)

    # Use temp directory for atomic operations
    temp_dir = tempfile.mkdtemp(prefix="pptx_split_")
    
    try:
        for i in range(slide_count):
            temp_file = Path(temp_dir) / f"temp_{i}.pptx"
            output_file = target_dir / f"slide_{i+1:03d}.pptx"
            
            # Clone source to temp
            shutil.copy2(source, temp_file)
            
            # Open temp, delete all slides except target
            try:
                prs = Presentation(temp_file)
                # Iterate backwards to avoid index shifting issues
                for slide_idx in range(len(prs.slides) - 1, -1, -1):
                    if slide_idx != i:
                        rId = prs.slides._sldIdLst[slide_idx].rId
                        prs.part.drop_rel(rId)
                        del prs.slides._sldIdLst[slide_idx]
                
                prs.save(str(output_file))
                logger.info(f"Processed slide {i+1}/{slide_count}")
            except Exception as e:
                logger.error(f"Failed processing slide {i+1}: {e}")
                raise

        logger.info(f"Successfully split {slide_count} slides to {target_dir}")
        
    except Exception as e:
        logger.error(f"Critical failure during processing: {e}")
        if target_dir.exists():
            shutil.rmtree(target_dir)
        raise
    finally:
        # Cleanup temp directory
        if os.path.exists(temp_dir):
            shutil.rmtree(temp_dir)

if __name__ == "__main__":
    # Default path for testing, override via command line
    default_path = r"C:\Users\ASUS\Downloads\Gsuite Shared With Me Data\drive-download-20240816T104542Z-003\Inleather Competitive Benchmarking Deck (28-04-24).pptx"
    
    if len(sys.argv) > 1:
        input_path = sys.argv[1]
    else:
        logger.info(f"No argument provided. Using default path: {default_path}")
        input_path = default_path

    split_presentation_robust(input_path)