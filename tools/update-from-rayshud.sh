#!/usr/bin/env bash
# Pulls the newest rayshud into mysthud.   Usage:  tools/update-from-rayshud.sh [remote] [branch]
#
# mysthud keeps some of rayshud's files under another name (X-base.res, with a small "#base"
# chain file at X.res, see #customizations/readme.txt). Git cannot follow that on its own, so
# this script merges rayshud's changes to X.res into X-base.res, keeps the chain file, and then
# rebuilds the drop-in options. The list of chained files comes from tools/customizations.py.
# It stops before the commit, so the result can be looked at first.
set -euo pipefail
cd "$(git rev-parse --show-toplevel)"

remote="${1:-upstream}"
branch="${2:-master}"
if command -v python3 >/dev/null 2>&1; then py=python3; else py=python; fi
chained="$("$py" tools/customizations.py --list)"

if ! git remote get-url "$remote" >/dev/null 2>&1; then
	git remote add "$remote" https://github.com/raysfire/rayshud.git
fi
if [ -n "$(git status --porcelain)" ]; then
	echo "Commit or stash your changes first." >&2
	exit 1
fi

git fetch "$remote" "$branch"
theirs="$remote/$branch"
old="$(git merge-base HEAD "$theirs")"
if [ "$old" = "$(git rev-parse "$theirs")" ]; then
	echo "Already up to date with $theirs."
	exit 0
fi

git merge --no-commit --no-ff "$theirs" || true

tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
todo=""
for t in $chained; do
	file="$t.res"
	base="$t-base.res"
	if ! git cat-file -e "$theirs:$file" 2>/dev/null; then
		echo "NOTE: rayshud no longer has $file, check $base by hand."
		todo="$todo $base"
		continue
	fi
	git show "$old:$file" > "$tmp/old.res" 2>/dev/null || : > "$tmp/old.res"
	git show "$theirs:$file" > "$tmp/new.res"
	if ! cmp -s "$tmp/old.res" "$tmp/new.res"; then
		if git merge-file -L mysthud -L rayshud-before -L rayshud-now "$base" "$tmp/old.res" "$tmp/new.res"; then
			git add "$base"
			echo "merged rayshud's changes into $base"
		else
			echo "CONFLICT in $base: fix the <<<<<<< marks, then: git add \"$base\""
			todo="$todo $base"
		fi
	fi
	# keep mysthud's chain file
	git checkout HEAD -- "$file"
done

# mysthud has its own README.md, rayshud's lives in .github and would hide it on GitHub
git rm -q --ignore-unmatch .github/README.md 2>/dev/null || true

if [ -z "$todo" ]; then
	"$py" tools/customizations.py
	"$py" tools/check.py || echo "Fix the problems above before the commit."
	git add "#customizations" resource/ui scripts
else
	echo "After fixing the files above, run: $py tools/customizations.py"
fi

echo
git status --short | grep -E '^(U.|.U|AA|DD) ' || echo "No other conflicts."
echo "Check the result in game, then: git commit"
