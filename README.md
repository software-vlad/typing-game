# ⌨️ Thumby Typing Game — Expo/React Native Typing Trainer

A self-contained typing game built with Expo/React Native (Expo Router), Zustand state, Reanimated animations, and expo-av audio. Cross-platform: iOS, Android, and web via Expo.

**DISCLAIMER: This is a personal/educational game project. I am not responsible for anything. Do not use for anything illegal.**

---

## What's inside

| Path | Role |
|------|------|
| `app/` | Expo Router screens: `index.tsx` (home), `game.tsx` (play), `results.tsx` (scorecard), `settings.tsx` (preferences), `_layout.tsx` (layout). |
| `src/` | Engine, store (Zustand), components, styles, types. |
| `build_hyperthumbv1.py` / `build_hyperthumbv2.py` | Asset builders (hyperthumb generation). |
| `update_game.py` | Game update tool. |

---

## Why it's useful

- **Self-contained React Native/Expo app** — one `npm install` + `npx expo start` and it runs on device or web.
- **Zustand store** — clean, fast global state for game progress, streaks, and settings.
- **Reanimated animations** — smooth key feedback and transitions.
- **expo-av audio** — sound effects and feedback.
- **Build scripts** — included Python tools to generate game assets and update content.

---

## Quick start

```bash
npm install
npx expo start          # iOS / Android / web via Expo CLI
# or web only
npx expo start --web
```

Settings live in `app/settings.tsx` and the Zustand store under `src/store`.

---

## Keywords

typing game, typing trainer, expo, react native, expo router, zustand, reanimated, expo-av, typescript, cross-platform, mobile app, typing speed, WPM, accuracy, game, self-contained, JavaScript, React, game assets, Python build tools