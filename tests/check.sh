#!/bin/sh
# Localisation and documentation checks. Never launches the app, controller or helper.
set -eu
root=$(CDPATH= cd "$(dirname "$0")/.." && pwd)
tmp=$(/usr/bin/mktemp -d)
trap '/bin/rm -rf "$tmp"' EXIT

for file in "$root/outputs/flclashx-guard/egress-guard" "$root/outputs/flclashx-guard/guard-guide" "$root/app/guard-authorize"; do
    /usr/bin/python3 -I -c 'import ast, sys; ast.parse(open(sys.argv[1], encoding="utf-8").read(), sys.argv[1])' "$file"
done
/usr/bin/python3 -I "$root/tests/FlClashXTests.py"
for file in "$root/app/build.sh" "$root/docs/tools/render-screenshots.sh" "$root"/outputs/flclashx-guard/*.command; do
    sh -n "$file"
done
for file in "$root/app/Info.plist" "$root"/app/Resources/*.lproj/*.strings; do
    /usr/bin/plutil -lint "$file"
done
test "$(/usr/bin/plutil -extract LSUIElement raw "$root/app/Info.plist")" = true

# Include the shipping views and models, excluding all top-level app launch code.
line=$(/usr/bin/awk '/^let application = NSApplication.shared$/ { print NR; exit }' "$root/app/main.swift")
test -n "$line"
/usr/bin/head -n $((line - 1)) "$root/app/main.swift" > "$tmp/main.swift"
/bin/cat "$root/tests/LocalizationTests.swift" >> "$tmp/main.swift"
bundle="$tmp/LocalizationTests.app/Contents"
/bin/mkdir -p "$bundle/MacOS" "$bundle/Resources"
/bin/cp "$root/app/Info.plist" "$bundle/Info.plist"
/bin/cp -R "${1:-"$root/app/Resources"}/en.lproj" "$bundle/Resources/"
/usr/bin/xcrun swiftc -swift-version 5 -target "$(/usr/bin/uname -m)-apple-macosx13.0" \
    "$tmp/main.swift" "$root/app/GuardService.swift" "$root/app/Localization.swift" \
    "$root/app/GuardMessages.swift" -o "$bundle/MacOS/FlClashXGuard"
"$bundle/MacOS/FlClashXGuard" -AppleLanguages '(zh-Hans)' -interfaceLanguage zh-Hans
/usr/bin/python3 -I "$root/tests/verify_docs.py" "$root"
