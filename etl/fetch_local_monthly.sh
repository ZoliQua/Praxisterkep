#!/bin/zsh
# Monthly archive of the Hungarian sources (etl/fetch_local.py), run by a
# launchd agent on the owner's Mac: every day at 09:00 and at login, but it
# does the work only once a month — the first run on or after the 1st that
# finds no EESZT register of the current month. A failed or impossible run
# raises a macOS notification each day until the month's archive is pushed.
set -u
REPO="${0:A:h:h}"
LOG="$HOME/Library/Logs/praxisterkep-fetch.log"
LOCK="${TMPDIR:-/tmp}/praxisterkep-fetch.lock"
MONTH=$(date +%Y-%m)

nudge() {
  osascript -e "display notification \"$1\" with title \"Praxistérkép\" subtitle \"Havi magyar letöltés\" sound name \"Glass\""
  echo "$(date '+%F %T') NUDGE: $1" >> "$LOG"
}

cd "$REPO" || { nudge "A repó nem található: $REPO"; exit 1; }
setopt nullglob
done=(data/raw/eeszt/neak_finszolg_${MONTH}-*.meta.json)
(( ${#done} )) && exit 0
mkdir "$LOCK" 2>/dev/null || exit 0
trap 'rmdir "$LOCK"' EXIT

{
  echo "== $(date '+%F %T') monthly fetch for $MONTH"
  if [[ $(git branch --show-current) != main ]]; then
    nudge "A repó nem a main ágon áll, a letöltés kimaradt. Futtasd kézzel: etl/fetch_local.py"
    exit 1
  fi
  git pull -q --ff-only || { nudge "A git pull nem sikerült, a letöltés kimaradt. Futtasd kézzel."; exit 1; }
  if ! caffeinate -i .venv/bin/python etl/fetch_local.py; then
    nudge "A letöltés elbukott (napló: ~/Library/Logs/praxisterkep-fetch.log). Futtasd kézzel: etl/fetch_local.py"
    exit 1
  fi
  git add data/raw
  git -c user.name="Dul Zoltán" commit -q -m "data: EESZT, NFSZ and waiting-list archive of $(date +%F)" -- data/raw \
    && git push -q \
    || { nudge "A letöltés kész, de a feltöltés (commit/push) nem sikerült. Nézd meg a repót."; exit 1; }
  osascript -e "display notification \"A $MONTH havi letöltés kész és feltöltve.\" with title \"Praxistérkép\""
  echo "== $(date '+%F %T') done"
} >> "$LOG" 2>&1
