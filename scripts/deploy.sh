#!/bin/sh
# Push roost to the Sprite and restart it. Run from the repo root.
#   ./scripts/deploy.sh        code, sample documents and the web pages
#   ./scripts/deploy.sh api    everything except the HTML pages
# Then ./scripts/smoke.sh for one live pass that cleans up after itself.
set -eu
cd "$(dirname "$0")/.."
files="service.py auth.py accounts.py userspace.py digest.py mail.py inbox.py store.py extract.py due.py \
       gateway.py box.py nest.py ingest.py decide.py ask.py rerank.py scripts/smoke.py \
       web/assets/schibsted-grotesk.woff2 web/assets/OFL.txt web/assets/layout.css sample-docs/*.md"
if [ "${1:-}" != "api" ]; then files="$files web/index.html web/404.html"; fi

printf 'Checking access to the selected Sprite…\n'
sprite info >/dev/null

set -- $files
total=$#
index=0
for f do
  index=$((index + 1))
  printf '[%s/%s] Uploading %s\n' "$index" "$total" "$f"
  # the gateway answers 503 now and then; try each file three times
  sprite file push -p "$f" "/home/sprite/roost/$f" ||
    { printf 'Retrying %s in 2 seconds.\n' "$f" >&2; sleep 2; sprite file push -p "$f" "/home/sprite/roost/$f"; } ||
    { printf 'Retrying %s in 5 seconds.\n' "$f" >&2; sleep 5; sprite file push -p "$f" "/home/sprite/roost/$f"; }
done
printf 'Restarting the Roost service…\n'
if ! sprite exec --no-stdin -- sprite-env services restart roost; then
  echo "Files uploaded. The Roost service could not be restarted. See Sprite setup in AGENTS.md." >&2
  exit 1
fi
sprite exec --no-stdin -- sprite-env services get roost
