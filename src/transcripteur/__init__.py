"""Package principal pour la CLI Transcripteur."""

# ctranslate2 (moteur de faster-whisper) a besoin des DLL CUDA 12 (cuBLAS, cuDNN)
# sous Windows. Elles sont installees via les packages pip nvidia-*-cu12 dans le
# venv ; on enregistre leurs dossiers bin/ avant tout chargement de ctranslate2.
import os as _os
import sys as _sys


def _register_nvidia_dll_dirs() -> None:
    if _sys.platform != "win32":
        return
    try:
        import site

        candidates = []
        for func in (site.getsitepackages, site.getusersitepackages):
            try:
                result = func()
                candidates.extend(result if isinstance(result, list) else [result])
            except Exception:
                continue
        for base in candidates:
            nvidia = _os.path.join(base, "nvidia")
            for sub in ("cublas", "cudnn", "cuda_nvrtc", "cuda_runtime"):
                bin_dir = _os.path.join(nvidia, sub, "bin")
                if _os.path.isdir(bin_dir):
                    try:
                        _os.add_dll_directory(bin_dir)
                    except (OSError, AttributeError):
                        pass
    except Exception:
        pass


_register_nvidia_dll_dirs()
