"""ReproDoctor — reprodutor de mídia (áudio, vídeo e audiolivros).

Uso:  python main.py [arquivos | pastas | playlists | URLs ...]
"""

import sys

from reprodoctor.app import main

if __name__ == "__main__":
    sys.exit(main())
