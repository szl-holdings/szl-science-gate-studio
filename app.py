# Compiled from GitHub immutable source; no code copied into this HF repo.
import os

os.environ["SZL_STUDIO_SOURCE_SHA"] = "0ee5c90e25778872d0fc7fc54e3e3ac200498309"
os.environ.setdefault("PORT", "7860")
from science_gate.studio import main

if __name__ == "__main__":
    main()
