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

## Growth rules for every script (the user, 19 December 2026: the page has few followers; make reels with strong hooks that engage people and win followers)
Aim, in this order: people stay past 3 seconds, watch to the end, send it to a friend, then follow.

1. HOOK, first 2 seconds, voice and screen together. Start in the middle of the story: the most surprising TRUE number, contradiction or open question. Never start with a date, a greeting, "today's news" or the channel's name. Pick a different type each time:
   - contradiction: "28 കോടിയുടെ റെക്കോർഡ്, പക്ഷേ മലയാളികൾക്ക് നിരാശ!"
   - open question: "ബ്ലാസ്റ്റേഴ്സ് ശരിക്കും ആരുടേത്?"
   - shock number: "312 റൺസ് വേണം. നഷ്ടമായത് ഒരേയൊരു വിക്കറ്റ്!"
   - consequence for the fan: what this result means for YOUR team tonight
   - who or what is it: hold the name back for 5 seconds, then reveal it
   Write three hooks, keep the strongest. The first screen carries it in at most 5 big words, readable without sound. The hook must be fully answered in the reel: no false or exaggerated claim.
2. HOLD. A new fact or turn every 5 to 7 seconds. Say early that something is coming ("അവസാനത്തെ ഫലമാണ് ഞെട്ടിച്ചത്") and give it near the end. Cut every sentence that adds nothing; shorter is better than padded.
3. TALK. One question fans truly argue about, with two clear sides ("ഗില്ലോ കോഹ്ലിയോ?"), or a score prediction before a match. Not "tell us your opinion". No "tag 3 friends", "share if you agree" or "comment YES": Instagram counts these as engagement bait.
4. SEND. Each reel holds one thing a fan would send to a friend: a stat that wins an argument, or a moment a rival fan must see.
5. FOLLOW. End with a reason, not a plea: what comes next and when ("നാളെ രാവിലെ 8-ന് എല്ലാ സ്കോറും ഇവിടെ"; the next episode's name). Only promise what is really planned.
6. TOPIC ORDER. Kerala Blasters and Malayali players first (so far by far the best reach on this page), then India cricket, then the big clubs with many fans in Kerala, then the rest. When the Blasters have played, the morning results reel opens with them, and the next 18:00 reel is about them.
7. CAPTION. The hook as the first line, then one fact, the question, the follow reason. Five exact hashtags.

LEARN. Before choosing topics, the evening run reads the last 15 reels' numbers: COMPOSIO_PROXY_EXECUTE, toolkit_slug instagram, GET /me/media, query fields=caption,timestamp,like_count,comments_count,insights.metric(reach,views,saved,shares,ig_reels_avg_watch_time,total_interactions), limit=15. Compare only reels at least 20 hours old: reach, shares and average watch time against the reel's length. Do more of what the best three did and drop what the worst three did, and tell the user in one line what was learned. If the series stays far below the other reels after 4 episodes, say so and suggest a change.
