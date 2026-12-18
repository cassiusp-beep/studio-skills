---
name: extracting-video-keyframes
description: Use when asked for the best or key frames, stills or a storyboard from a video (.mov, .mp4) or an animated GIF, for a portfolio, deck or poster.
---

# Extracting video and GIF keyframes

## Overview
Map the whole video first, then choose **one frame per story beat**. Within each beat, take the **stillest** frame, so nothing is caught mid-crossfade or mid-motion. Name the files after the beat.

## Video recipe (ffmpeg)
1. **Probe:** `ffprobe -v error -show_entries format=duration:stream=width,height,r_frame_rate,nb_frames -of compact in.mov`
2. **Contact sheet at 1 fps** (cell index = seconds):
   `ffmpeg -i in.mov -vf "fps=1,scale=256:-1,tile=8x6" -frames:v 2 sheet_%d.jpg`
   Homebrew ffmpeg may lack `drawtext`, so don't try to burn in timestamps.
3. **Read the sheets and list the beats** (setting, action, UI state, ending), each with an approximate time.
4. **Find the stillest frame near each beat:** decode ±0.6 s as grey 320×180 frames and pick the frame with the least `|f[i+1]-f[i]| + |f[i]-f[i-1]|`.
   ```python
   raw = subprocess.run(["ffmpeg","-v","error","-ss",str(t0),"-t","1.2","-i",V,
          "-vf","scale=320:180,format=gray","-f","rawvideo","-"],capture_output=True).stdout
   f = np.frombuffer(raw,np.uint8).reshape(-1,180,320).astype(np.int16)
   ```
5. **Extract at full size:** `ffmpeg -ss <t> -i in.mov -frames:v 1 -n NN_beat_name.png`
6. **Look at all the picks in one grid.** Replace any that show two overlapping screens (crossfades), duplicate a neighbour, or miss a beat. A beat with real motion (walking, a toss) can keep its blur.
7. **Aim for 10 to 20 frames.** Also say which ones to cut for a shorter set.

## GIF recipe
- Use the **source frame folders** (`*_frames/f_NNN.png`, full size), not the GIF's 256-colour frames.
- Take the frames from the **accepted** version in the decision log, not the newest folder.
- Three key frames per GIF: start state, peak action, resolution. Check that the third frame shows what its name says ("tile fades" was actually "drawer empty").
- If a GIF only exists at low resolution, say so, and give its size.

## Output
Number in story order with the beat in the name: `07_seed_tile_in_hand.png`. Put them where the user asked (the demo folder). Log the source path and timestamps.
