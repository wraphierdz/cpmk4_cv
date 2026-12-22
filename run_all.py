from pathlib import Path
import os
import subprocess
import sys


def main():
    root = Path(__file__).resolve().parent
    local = root / ".venv" / ("Scripts/python.exe" if os.name == "nt" else "bin/python")

    if local.is_file() and Path(sys.executable).resolve() != local.resolve():
        return subprocess.call([str(local), str(Path(__file__).resolve())], cwd=root)
    os.chdir(root)
    from jupyter_client import KernelManager
    from nbclient import NotebookClient
    import nbformat

    output = root / "outputs" / "notebooks"
    output.mkdir(parents=True, exist_ok=True)
    for name in ("CPMK4_5054241044.ipynb",):
        notebook = nbformat.read(root / name, as_version=4)
        nbformat.validate(notebook)
        for cell in notebook.cells:
            if cell.cell_type == "code":
                cell.outputs = []
                cell.execution_count = None
        manager = KernelManager(kernel_name="python3")
        manager.kernel_spec.argv[0] = sys.executable
        client = NotebookClient(notebook, km=manager, timeout=1800, record_timing=False)
        print(f"Running {name}", flush=True)
        try:
            with client.setup_kernel(cleanup_kc=True):
                for index, cell in enumerate(notebook.cells):
                    if cell.cell_type == "code":
                        print(f"  Sel {index + 1} / {cell.id}", flush=True)
                    client.execute_cell(cell, index)
                    for item in cell.get("outputs", []):
                        if item.output_type == "stream":
                            print(item.text, end="", flush=True)
                    nbformat.write(notebook, output / name)
        except Exception:
            nbformat.write(notebook, output / name)
            print(f"Proses berhenti. Detail tersedia di {output / name}", file=sys.stderr)
            raise
    print("Done. Tabel eksperimen di hasil/ dan PNG rekonstruksi serta grid di outputs/.")
    print("Notebook hasil eksekusi tersimpan di outputs/notebooks/.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
