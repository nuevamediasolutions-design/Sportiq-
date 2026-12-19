# SPORTIQ video kit

Make one 1080x1920 Malayalam news reel from an ElevenLabs voice.

Setup in an empty work folder:
  cp -r <repo>/kit/* . ; npm init -y ; npm i @fontsource/anek-malayalam
  needs python playwright, google-chrome, ffmpeg (set CHROME to another Chromium if needed)

1. Voice: ElevenLabs creative_generate_speech, model eleven_v4, voice Unkn6jPAqw7ltVslVduh (Mahendran J), generations_count 1,
   prompt "[professional news anchor, clear and confident] " + script. About 0.5 credit a character; about 17 characters a second.
2. Read creative_get_flow_run_status with _save_result_to_file until all_completed (poll about every 40 s).
3. python3 get.py NAME STATUS_FILE (runs align.py and takes the real word timings when the status has them). align.py alone : downloads NAME.mp3, writes NAME.json with word timings found from the pauses.
   Check the printed ratios: every clause should be roughly 0.7 to 1.3. If the status has media[0].words, use those timings instead
   (drop the [..] tag words). One voice per status file: use one session_id per call.
4. Write NAME.py as in examples/: scenes are (index of first spoken word, lambda T: html). A new scene every 2 to 5 seconds.
   Helpers: h, k, num, card, st, row, vs, jersey, paper, bar, photo ; stadium(NAME, crowd colours) after build().
5. python3 shoot.py NAME test : draws a frame of each scene and prints any text past the margins. Look at them, fix sizes.
   (h(): about 1.0 of 936 px = 9 to 10 Malayalam letters at 130 px.)
6. python3 shoot.py NAME full : writes NAME.mp4 (about 1.5 minutes of work for each 25 seconds of video).

Same look for every reel: tag top left, SPORTIQ 24 top right, highlighted captions, source line, AI voice note.
Pictures: files the owner has put in kit/assets, and freely licensed photos of places and things (stadium, city, trophy) from
Wikimedia Commons with a credit on the picture: photo(T(i), "file.jpg", 620, "Photo: author, CC BY-SA 4.0"). No player photos, club crests
or league logos taken from the web; those come only from kit/assets.

## Background music: REQUIRED on every reel (the user, 19 December 2026: never forget it)
After `shoot.py NAME full`: `python3 music.py NAME "hit,times" "cheer,times"` (seconds; hits at big reveals, cheers at goals; both may be empty), then `bash mix.sh NAME`.
The music is original, drawn in code, costs no credits, and drops under the voice by itself. Do not use songs from the web.

## Daily football results reel (08:00 every day)
`scores.py` has the scenes: `league()` (up to 5 matches a scene) and `big()`; `examples/scores_layout.py` shows the layout, tag and colours to keep every day.
