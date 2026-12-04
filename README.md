# IPTV Auto Register + Proxy

auto-registers for a free IPTV trial on iptvload.org every 22 hours, then proxies the Xtream Codes API so you use a single permanent username/password in your IPTV player.

## deploy on render.com

1. push this repo to github
2. go to [render.com](https://render.com) → New → Web Service
3. connect your github repo
4. set environment variables:
   - `PROXY_USER` — your custom username (e.g. `myuser`)
   - `PROXY_PASS` — your custom password (e.g. `mypass123`)
5. deploy (render detects `render.yaml` automatically)

## IPTV player setup

in your IPTV player (TiviMate, Smarters, etc.):

| field | value |
|-------|-------|
| **Type** | Xtream Codes |
| **Server URL** | `https://your-app.onrender.com` |
| **Username** | your `PROXY_USER` value |
| **Password** | your `PROXY_PASS` value |

## Cloudflare Turnstile Solver

Uses `cfsolve-python==0.1.4` (`Profile.CHROME_149_LINUX`) via `solve_turnstile.py` and `curl_cffi` via `tls_client.py`.
