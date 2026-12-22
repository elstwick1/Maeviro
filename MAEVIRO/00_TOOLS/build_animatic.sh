#!/usr/bin/env bash
# MAEVIRO EP01 animatic builder - zero-credit path (ffmpeg)
set -euo pipefail
cd "$(dirname "$0")/.."
SRC=07_CORRECTIONS
TMP=/tmp/maeviro_anim
rm -rf "$TMP"; mkdir -p "$TMP"

# panel:duration(frames @24fps):motion
# durations from doc 50: 35,30,50,80,45,65,65,60,55,55 = 540s
PANELS=(
 "P01:840:in"
 "P02:720:in"
 "P03:1200:pan_right"
 "P04:1920:out"
 "P05:1080:in"
 "P06:1560:in"
 "P07:1560:out"
 "P08:1440:in"
 "P09:1320:pan_left"
 "P10:1320:out"
)

i=0
for p in "${PANELS[@]}"; do
  id="${p%%:*}"; rest="${p#*:}"; fr="${rest%%:*}"; mv="${rest##*:}"
  img="$SRC/MAEVIRO_EP01_SB_${id}_v002.png"
  case "$mv" in
    in)   Z="zoompan=z='min(1.000+0.055*on/${fr},1.055)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=${fr}:s=1920x1080:fps=24" ;;
    out)  Z="zoompan=z='max(1.055-0.055*on/${fr},1.0)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=${fr}:s=1920x1080:fps=24" ;;
    pan_right) Z="zoompan=z='1.06':x='(iw-iw/zoom)*on/${fr}':y='ih/2-(ih/zoom/2)':d=${fr}:s=1920x1080:fps=24" ;;
    pan_left)  Z="zoompan=z='1.06':x='(iw-iw/zoom)*(1-on/${fr})':y='ih/2-(ih/zoom/2)':d=${fr}:s=1920x1080:fps=24" ;;
  esac
  # first panel fades in, last fades out
  EXTRA=""
  if [ "$id" = "P01" ]; then EXTRA=",fade=t=in:st=0:d=0.9"; fi
  if [ "$id" = "P10" ]; then EXTRA=",fade=t=out:st=53.2:d=1.8"; fi
  ffmpeg -y -loglevel error -i "$img" -vf "scale=2880:1620:flags=lanczos,${Z},format=yuv420p${EXTRA}" \
    -c:v libx264 -preset veryfast -crf 20 -r 24 -frames:v "$fr" "$TMP/seg_${i}.mp4"
  echo "built seg $i ($id, $fr frames, $mv)"
  i=$((i+1))
done

# concat
: > "$TMP/list.txt"
for j in $(seq 0 9); do echo "file '$TMP/seg_${j}.mp4'" >> "$TMP/list.txt"; done
ffmpeg -y -loglevel error -f concat -safe 0 -i "$TMP/list.txt" -c copy "$TMP/video.mp4"

# --- temporary audio bed (synthetic, no licensed material)
# brown-noise room tone, soft alarm at start, gentle resolving pad at the end
ffmpeg -y -loglevel error -f lavfi -t 540 -i "anoisesrc=color=brown:duration=540:amplitude=0.06:sample_rate=44100" \
  -f lavfi -t 2 -i "sine=frequency=880:duration=0.14:sample_rate=44100" \
  -f lavfi -t 540 -i "sine=frequency=220:duration=540:sample_rate=44100" \
  -f lavfi -t 540 -i "sine=frequency=261.6:duration=540:sample_rate=44100" \
  -f lavfi -t 540 -i "sine=frequency=329.6:duration=540:sample_rate=44100" \
  -filter_complex "\
[0:a]lowpass=f=350,volume=0.30,afade=t=in:st=0:d=0.8[tone];\
[1:a]volume=0.10,adelay=600|600,apad=whole_dur=540[alarm];\
[2:a]volume=0.05[pad1];[3:a]volume=0.045[pad2];[4:a]volume=0.04[pad3];\
[pad1][pad2][pad3]amix=inputs=3:normalize=0,volume='if(lt(t,490),0,min((t-490)/8,1))*0.9':eval=frame,afade=t=out:st=535:d=5[pad];\
[tone][alarm][pad]amix=inputs=3:normalize=0:duration=longest,alimiter=limit=0.9[a]" \
  -map "[a]" -c:a pcm_s16le "$TMP/audio.wav"

# --- mux
ffmpeg -y -loglevel error -i "$TMP/video.mp4" -i "$TMP/audio.wav" -c:v copy -c:a aac -b:a 128k -shortest \
  "08_ANIMATIC/MAEVIRO_EP01_ANIMATIC_v001.mp4"

cp "08_ANIMATIC/MAEVIRO_EP01_ANIMATIC_v001.mp4" "09_FINAL_EXPORTS/MAEVIRO_EP01_ANIMATIC_v001.mp4"
echo "DONE"
