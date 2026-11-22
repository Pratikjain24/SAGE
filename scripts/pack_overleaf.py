"""Pack all paper source files, figures, tables, and compiled outputs into SAGE_Overleaf_Upload.zip."""
import os
import zipfile
from pathlib import Path

def pack_overleaf(output_zip: str = "paper/SAGE_Overleaf_Upload.zip"):
    paper_dir = Path("paper")
    zip_path = Path(output_zip)
    
    # Files to include at the root of the zip
    include_extensions = {".tex", ".bib", ".cls", ".bbl", ".pdf"}
    
    files_to_pack = []
    
    for item in paper_dir.iterdir():
        if item.is_file() and item.suffix in include_extensions:
            # Exclude the zip itself if it exists in paper/
            if item.name != zip_path.name:
                files_to_pack.append((item, item.name))
                
    # Add all figures
    figures_dir = paper_dir / "figures"
    if figures_dir.exists():
        for fig in figures_dir.iterdir():
            if fig.is_file():
                files_to_pack.append((fig, f"figures/{fig.name}"))
                
    # Add all tables
    tables_dir = paper_dir / "tables"
    if tables_dir.exists():
        for tbl in tables_dir.iterdir():
            if tbl.is_file() and tbl.suffix in {".tex", ".json", ".md"}:
                files_to_pack.append((tbl, f"tables/{tbl.name}"))
                
    print(f"Packaging {len(files_to_pack)} files into {zip_path}...")
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as z:
        for file_path, arcname in sorted(files_to_pack, key=lambda x: x[1]):
            z.write(file_path, arcname)
            print(f"  + {arcname}")
            
    print(f"Successfully packaged {zip_path} ({zip_path.stat().st_size / 1024:.1f} KB).")

if __name__ == "__main__":
    pack_overleaf()
