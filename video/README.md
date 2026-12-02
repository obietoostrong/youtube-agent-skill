# Making an episode

1. Write the episode into `scenes.py` (scenes, lines, cards, sources). Check every claim against a source first.
2. Voice: `/opt/kokoro/v/bin/python tts.py` (Kokoro, Apache 2.0). The environment setup script installs it.
3. Video, Shorts, thumbnail: `python3 build_video.py` (needs ffmpeg and Playwright, both preinstalled).
4. Copy the outputs from `/home/user/obietoostrong/ep1/` into `output/`. Paths in the scripts are for episode 1.
