# Sources — Spotify (native Android app)

**These screenshots show the native Android app**, not a website. They were captured on a personal
Google Pixel 10 (1080×2424 px, 420 dpi = density 2.625, so 411.43×923.43 dp) with
`adb exec-out screencap -p`, on 2026-12-18. The Android status bar was put in demo mode
(clock 09:41, battery 100 %); two notification icons (Gmail, VPN) stayed visible in it.
The bottom of every screen shows the gesture navigation handle. Dark theme, signed in.

| File | Screen | Captured | Notes |
|---|---|---|---|
| `screens/spotify_home.png` | Home | 2026-12-18 01:19 UTC | profile avatar masked (top left) |
| `screens/spotify_playlist.png` | a playlist | 2026-12-18 01:18 UTC | - |
| `screens/spotify_search.png` | Search (browse categories) | 2026-12-18 01:19 UTC | profile avatar masked (top left) |

Personal data was masked before analysis with an opaque box filled with the surrounding colour (not a blur, so nothing can be recovered): the profile avatar at the top left of `spotify_home` and `spotify_search`. Nothing else was changed.
The app's real typeface is not in the font table: the measurements assume Roboto (see `tokens.json`,
`typography.font_family`), as for every example without a checked font.
Spotify is a trademark of its owner; the screenshots are included only to document the measurements.
