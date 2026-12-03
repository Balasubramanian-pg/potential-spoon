from pathlib import Path
import fitz  # pymupdf


def split_pdf_to_images(
    pdf_path: str,
    output_dir: str | None = None,
    dpi: int = 200,
    prefix: str = "page",
    fmt: str = "png"
) -> list[Path]:
    """
    Convert each page of a PDF into a sequentially numbered image file.

    Args:
        pdf_path: Absolute or relative path to the source PDF.
        output_dir: Directory for output images. Defaults to PDF's parent directory.
        dpi: Resolution for rendering. Higher values increase quality and file size.
        prefix: Filename prefix before the sequence number.
        fmt: Imag