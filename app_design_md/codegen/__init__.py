"""Theme code generators: tokens.json -> theme/ files (SwiftUI, Compose, RN, CSS, Tailwind, DTCG).

`theme_files` and `platform_docs` are the only entry points; both build the same model, so the
DESIGN-*.md guides embed exactly the code that is written to theme/ (no drift).
"""
from . import kotlin, prompt, specimen, swift, web
from .model import build

THEME_DIR = "theme"


def theme_files(tokens) -> dict:
    m = build(tokens)
    return {
        THEME_DIR + "/Theme.swift": swift.render(m),
        THEME_DIR + "/Theme.kt": kotlin.render(m),
        THEME_DIR + "/theme.ts": web.render_ts(m),
        THEME_DIR + "/tokens.css": web.render_css(m),
        THEME_DIR + "/tailwind.preset.js": web.render_tailwind(m),
        THEME_DIR + "/tokens.dtcg.json": web.render_dtcg(m),
    }


_DOCS = [
    ("DESIGN-swiftui.md", "SwiftUI", "Theme.swift", "swift", [
        "Add `theme/Theme.swift` to your Xcode target (iOS 15+).",
        "Use the tokens: `Text(\"Title\").font(AppTheme.Fonts.body).foregroundStyle(AppTheme.Colors.textPrimary)`.",
        "Colours with a light and a dark value adapt to the system appearance on their own.",
    ]),
    ("DESIGN-android.md", "Jetpack Compose", "Theme.kt", "kotlin", [
        "Add `theme/Theme.kt` to your app module and fix its `package` line.",
        "Wrap your UI: `AppTheme { MyScreen() }` — `MaterialTheme.colorScheme`, `typography` and `shapes` then carry the measured values.",
        "Spacing lives in `Dimens`, extra colours in `AppColors`.",
    ]),
    ("DESIGN-expo.md", "React Native / Expo", "theme.ts", "ts", [
        "Copy `theme/theme.ts` into your project.",
        "`const { colors, typography, spacing, radii } = useTheme();` then `style={{ color: colors.textPrimary, ...typography.body }}`.",
        "With NativeWind or Tailwind, add `theme/tailwind.preset.js` to `presets` and use `bg-background dark:bg-background-dark`.",
    ]),
]


def platform_docs(tokens) -> dict:
    m = build(tokens)
    files = theme_files(tokens)
    out = {}
    for fname, label, code_file, lang, steps in _DOCS:
        L = ["# %s (%s) — %s theme, measured" % (m["app"], m["platform_label"], label), "",
             "> Generated from `tokens.json`. The code below is the file `theme/%s`, written next to "
             "this page by the same run. Every number was measured on the screenshots; role names are "
             "inferred; anything not measured is a comment, never a value." % code_file, "",
             "## Use it", ""]
        L += ["%d. %s" % (i, s) for i, s in enumerate(steps, 1)]
        L += ["", "Other formats in `theme/`: `tokens.css` (CSS custom properties), `tailwind.preset.js`, "
              "`tokens.dtcg.json` (W3C design tokens), `Theme.swift`, `Theme.kt`, `theme.ts`.", "",
              "## %s" % code_file, "", "```" + lang, files[THEME_DIR + "/" + code_file].rstrip("\n"), "```", ""]
        out[fname] = "\n".join(L)
    return out
