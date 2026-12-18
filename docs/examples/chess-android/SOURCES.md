# Sources — Chess.com (native Android app)

**These screenshots show the native Android app**, not a website. They were captured on a personal
Google Pixel 10 (1080×2424 px, 420 dpi = density 2.625, so 411.43×923.43 dp) with
`adb exec-out screencap -p`, on 2026-12-18. The Android status bar was put in demo mode
(clock 09:41, battery 100 %); two notification icons (Gmail, VPN) stayed visible in it.
The bottom of every screen shows the gesture navigation handle. Dark theme, signed in.

| File | Screen | Captured | Notes |
|---|---|---|---|
| `screens/chess_home.png` | Home | 2026-12-18 01:19 UTC | avatar, ratings, "Recommended match" card and "Friends" row masked |
| `screens/chess_new_game.png` | new game setup | 2026-12-18 01:20 UTC | - |
| `screens/chess_puzzles.png` | Puzzles | 2026-12-18 01:20 UTC | - |

Personal data was masked before analysis with opaque boxes filled with the surrounding colour (not a blur, so nothing can be recovered): on `chess_home` the profile avatar, the puzzle rating, the "Recommended match" card (a friend's name and avatar), the game ratings row and the "Friends" row; on `chess_puzzles` the puzzle rating. Nothing else was changed.
The app's real typeface is not in the font table: the measurements assume Roboto (see `tokens.json`,
`typography.font_family`), as for every example without a checked font.
Chess.com is a trademark of its owner; the screenshots are included only to document the measurements.
