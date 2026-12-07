#!/usr/bin/env bash
# Builds a throwaway repo with a merge conflict, so you can show how to fix one.
# Run:  bash git_conflict_demo.sh      (then:  cd conflict-demo)
set -e
rm -rf conflict-demo && mkdir conflict-demo && cd conflict-demo
git init -q -b main
git config user.name "Demo"; git config user.email "demo@example.com"

cat > health.py <<'PY'
def health():
    return {"status": "ok"}
PY
git add health.py && git commit -q -m "feat: add health endpoint"

git switch -q -c feat/health-version
cat > health.py <<'PY'
def health():
    return {"status": "healthy", "version": "0.2.0"}
PY
git commit -q -am "feat: add version to health"

git switch -q main
cat > health.py <<'PY'
def health():
    return {"status": "up"}
PY
git commit -q -am "fix: change health wording"

echo ""
echo "Done. Now run:"
echo "  cd conflict-demo"
echo "  git merge feat/health-version     # this will report a CONFLICT"
echo "  cat health.py                     # see the <<<<<<< markers"
