# Send X to @hammsyyh_ — make.fun entry

A short video recommending people follow
[@hammsyyh_](https://x.com/hammsyyh_) for AI agent, Web3 and crypto
insights, made for the make.fun bounty
`u-hamsyh-send-x-to-hammsyyh-257cec1c`.

## The video

`video/follow-hammsyyh.mp4` — 8 seconds, 1280x720, H.264.
Made in this session with a hand-rolled pure-stdlib Python PNG writer
(`tools/gen_backgrounds.py`, gradient backgrounds) and ffmpeg
(`video/filter.txt`: animated text slides + a sweeping highlight bar).
On-screen text: `@hammsyyh_` and `AI Agents • Web3 • Crypto`.

## The post

Post the video natively on X from a public account with this text:

> Follow @hammsyyh_ if you want sharp AI agent, Web3 and crypto insights without the noise — one of the few accounts I actually learn from daily. #AI #AIAgents #Web3 #Crypto makefun-bilberry-carbon-medal

Then replace the placeholder in `POST.json` with the real post URL
(`https://x.com/<handle>/status/<id>`) — the placeholder as shipped is
not a real post and the entry gate refuses it.

## The program

`main.ts` (Node 22, stdlib only) copies `POST.json` from the repo root
to `/output/POST.json`. Run it locally:

```sh
mkdir -p out && MAKEFUN_BOT_DIR=. MAKEFUN_OUTPUT_DIR=out node main.ts
```
