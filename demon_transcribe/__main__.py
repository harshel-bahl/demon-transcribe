"""Entry point for `python -m demon_transcribe`."""
import sys
import ctypes

_MUTEX_NAME = "DemonTranscribe_SingleInstance_Mutex"
_kernel32 = ctypes.windll.kernel32
_mutex = _kernel32.CreateMutexW(None, False, _MUTEX_NAME)
if _kernel32.GetLastError() == 183:
    print("demon-transcribe is already running.")
    sys.exit(0)

from demon_transcribe.main import DemonTranscribe

config_path = sys.argv[1] if len(sys.argv) > 1 else "config.yaml"
app = DemonTranscribe(config_path=config_path)
app.run()
