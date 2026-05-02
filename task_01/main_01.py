from pathlib import Path
import shutil


def copy_fiel(outfolder: Path, infolder: Path | None = None) -> None:
    if infolder is None:
        infolder = Path.cwd()/"task_01"/"dist"

    try:
        if outfolder.is_dir():
            for child in outfolder.iterdir():
                copy_fiel(child, infolder)
            return
        
        exp = outfolder.suffix.lstrip(".")  or "no_ext"
        target_dir = infolder/exp
        dst = target_dir/outfolder.name

        try:
            dst.parent.mkdir(parents=True, exist_ok=True)
        except OSError as e:
            print(f"Cannot create directory {target_dir}: {e}")
            return
        try:
            shutil.copy2(outfolder, dst)
        except (OSError, shutil.Error) as e:
            print(f"Cannot copy failed {outfolder} -> {dst}: {e}")
   
    except PermissionError as e:
        print(f"Permission denied: {outfolder} ({e})")
    
    except Exception as e:
        print(f"Unexpected error with {outfolder}: {e}")

            

if __name__ == "__main__":
    outfolder = Path("task_01/temp")
    copy_fiel(outfolder, Path("task_01/copy_temp"))
    copy_fiel(outfolder)