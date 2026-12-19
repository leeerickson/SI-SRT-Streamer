SI SRT Streamer for macOS
=========================

Install: open the .dmg and drag "SRT Streamer" to Applications (or unzip the .zip and move the app there).

First start: if the download is not notarized, macOS says it can't check the app. Right-click the app,
choose Open, then Open again. You only do this once.

Permissions: macOS asks the first time the app uses them. If you said no, turn them on in
System Settings > Privacy & Security:
  - Screen & System Audio Recording, to capture a screen
  - Camera, for cameras and capture cards
  - Microphone, for microphones and audio interfaces
Restart the app after changing a permission.

System audio: macOS can't capture what plays through the speakers by itself. Install a loopback
driver such as BlackHole (free), send the sound to it, and pick it as the audio source.

FFmpeg (with SRT) is inside the app; its licence is in FFMPEG-LICENSE.txt. This build streams with
FFmpeg's own SRT; SRT link statistics and the link test need the SRT library (brew install srt).
