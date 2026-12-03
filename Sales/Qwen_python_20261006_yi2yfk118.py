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
        fmt: Image format ('png', 'jpeg', etc.). Must be supported by PyMuPDF.

    Returns:
        List of Path objects for all generated image files, in page order.
    """
    source = Path(pdf_path)
    if not source.exists():
        raise FileNotFoundError(f"PDF not found: {source}")

    dest_dir = Path(output_dir) if output_dir else source.parent
    dest_dir.mkdir(parents=True, exist_ok=True)

    doc = fitz.open(str(source))
    zoom = dpi / 72.0
    matrix = fitz.Matrix(zoom, zoom)

    generated: list[Path] = []
    total_pages = len(doc)
    width = len(str(total_pages))

    try:
        for page_num in range