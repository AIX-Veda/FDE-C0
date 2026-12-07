# Part 2 · Lecture commands: copy, paste, explain

Open this file next to the slides. Find the slide's title below, copy a command, paste it, then read the line under it.

- Each command is in its own box, so one click copies one command.
- Replace words in CAPITALS (like `PID_NUMBER` or `YOUR_USERNAME`) before you run them.
- 🪟 = Windows (inside **Ubuntu / WSL**), 🍎 = Mac. Unmarked = same on both.
- Venv must be on for Python and FastAPI commands: `source ~/projects/AIxVeda_Week1_Part2_Code/.venv/bin/activate`
- The demo project is `~/projects/support_bot`. Reset it any time with the **Reset button** in the first section.

---


## Before class (do once)

Do this before students arrive. Everything below assumes the folder `~/projects`.

> 🪟 Windows: type all of this in the **Ubuntu (WSL)** window. 🍎 Mac: in **Terminal**.

```bash
mkdir -p ~/projects && cd ~/projects
```
Makes the projects folder and goes into it.

```bash
unzip ~/Downloads/AIxVeda_Week1_Part2_Code.zip
```
Unpacks the code pack. 🪟 Windows: the zip is in your Windows Downloads, so use `unzip /mnt/c/Users/YOUR_WINDOWS_NAME/Downloads/AIxVeda_Week1_Part2_Code.zip`. If `unzip` is missing: `sudo apt install unzip`.

```bash
cd ~/projects/AIxVeda_Week1_Part2_Code
```
Goes into the code pack.

```bash
python3 -m venv .venv
```
Creates a virtual environment. 🪟 If it fails: `sudo apt install python3-venv` and try again.

```bash
source .venv/bin/activate
```
Turns the environment on. The prompt now starts with `(.venv)`.

```bash
pip install -r requirements.txt
```
Installs FastAPI, uvicorn, httpx, pytest and the rest.

```bash
cp -r starter/support_bot ~/projects/support_bot
```
Makes the **live demo copy** of Part 1's project. All the demos below happen in `~/projects/support_bot`.

```bash
cp demo_files/app.log ~/projects/support_bot/app.log
```
Puts the sample log file into the demo project (used for the grep demo).

```bash
rm -rf ~/projects/support_bot && cp -r starter/support_bot ~/projects/support_bot && cp demo_files/app.log ~/projects/support_bot/app.log
```
**Reset button.** Use this to start the demo project from scratch if you make a mess.


---

# Terminal and Linux


## Open your terminal

Everyone should be in this window. Windows = Ubuntu. Mac = Terminal.

```bash
pwd
```
Prints the folder you are in. Everyone should see their home folder.

```bash
whoami
```
Prints your username.

```bash
echo $SHELL
```
Shows which shell you are using. Mac says `/bin/zsh`, Ubuntu says `/bin/bash`.

> Say: the prompt ends in `$` on Windows and `%` on Mac. That is only bash vs zsh. The commands are the same.


## One-time setup

This is the pre-work. Show it, do not walk through it.

**🪟 Windows**

```bash
wsl --install
```
Run in **PowerShell as administrator**, then restart. Installs Ubuntu inside Windows.

```bash
sudo apt update && sudo apt install -y git curl lsof unzip python3-venv
```
Run inside Ubuntu. Installs the tools we need.

**🍎 Mac**

```bash
xcode-select --install
```
Installs Apple's command line tools (includes git).

> Homebrew: copy the one-line install command from https://brew.sh (it changes, so do not paste an old one).

```bash
brew install git gh
```
Installs git and the GitHub CLI.

**Both**

```bash
git --version && python3 --version && curl --version | head -1
```
Checks the three tools are installed.

```bash
mkdir -p ~/projects
```
Windows rule: projects live **inside Ubuntu** (`~/projects`), never under `C:\`. It is faster and file permissions work.


## Same task, different OS

**🪟 Windows (Ubuntu)**

```bash
explorer.exe .
```
Opens this folder in Windows File Explorer.

```bash
pwd | clip.exe
```
Copies the output to the Windows clipboard.

```bash
sudo apt install tree
```
Installs a tool (apt is Ubuntu's installer).

```bash
ls /mnt/c/Users
```
Windows files are visible here. Do **not** keep projects there.

**🍎 Mac**

```bash
open .
```
Opens this folder in Finder.

```bash
pwd | pbcopy
```
Copies the output to the clipboard.

```bash
brew install tree
```
Installs a tool (brew is the Mac installer).

**Both**

```bash
code .
```
Opens the folder in VS Code. Use `cursor .` for Cursor.

```bash
echo ~
```
Prints the home folder. Ubuntu `/home/priya`, Mac `/Users/priya`.


## The shell mental model

Always start here: `cd ~/projects/support_bot`

```bash
cd ~/projects/support_bot
```
Goes to the demo project. `~` means your home folder.

```bash
pwd
```
Where am I?

```bash
ls
```
What is in this folder?

```bash
cd app
```
Goes into the `app` folder (a relative path).

```bash
pwd
```
Now we are one level down.

```bash
cd ..
```
`..` means one level up.

```bash
ls ./app
```
`.` means this folder. A **relative** path starts from where you are.

```bash
ls ~/projects/support_bot/app
```
An **absolute** path starts from the top. Same result, different way to say it.

```bash
cd ~
```
Goes home from anywhere.

```bash
cd ~/projects/support_bot
```
Back to the project.


## Everyday commands

Folder: `~/projects/support_bot`

```bash
pwd
```
Where am I?

```bash
ls -la
```
Lists everything, including hidden files like `.env.example`, with details.

```bash
cd app
```
Move into a folder.

```bash
cd ..
```
Move back up.

```bash
mkdir -p app/routers
```
Makes folders. `-p` also makes missing parent folders.

```bash
cp .env.example .env
```
Copies a file. This is how we make our `.env`.

```bash
echo "scratch notes" > notes.txt
```
Makes a small file to practise on.

```bash
mv notes.txt notes_old.txt
```
Moves or renames a file.

```bash
rm notes_old.txt
```
Deletes a file. **There is no recycle bin.**

```bash
cat app/main.py
```
Prints a whole file on screen.

```bash
tail -f app.log
```
Follows a log file live. Press **Ctrl+C** to stop.

> Live demo for `tail -f`: open a **second terminal**, then run the next command. The new line appears in the first window.

```bash
echo "2026-12-06 10:00:00 ERROR demo line" >> ~/projects/support_bot/app.log
```
Adds a line to the log. Watch it appear in the `tail -f` window.

> Tips: **Tab** completes names. **↑** repeats your last command. **Ctrl+C** stops a running command.

```bash
rmdir app/routers
```
Clean-up: removes the empty folder we made.


## Pipes and grep

Folder: `~/projects/support_bot`. A pipe `|` sends the output of one command into the next.

```bash
cat app.log | grep ERROR
```
Shows only the lines that contain ERROR.

```bash
cat app.log | grep ERROR | wc -l
```
Counts those lines (`wc -l` = count lines).

```bash
grep " 500 " app.log
```
Finds server errors (HTTP 500).

```bash
tail -f app.log | grep " 500 "
```
Watches the log live and shows only 500s. Ctrl+C to stop.

```bash
echo "2026-12-06 10:05:00 ERROR POST /chat 500 1900ms" >> app.log
```
In a second terminal: adds a 500 line. It shows up in the window above.

```bash
grep -rn "FAQ_PATH" .
```
Searches every file in this project for a word. Shows file name and line number. This answers: where is this setting used?

```bash
grep -rn "OPENAI_API_KEY" .
```
Finds nothing today. Next week this is where the LLM key will show up.

> 🧭 FDE moment: at a client site, logs plus grep is your first debugger.


## Environment variables and PATH

Folder: `~/projects/support_bot`

> Start with the venv **off**: type `deactivate` first, so the `which python` difference shows later.

```bash
export APP_NAME=support-bot
```
Sets a variable for this terminal. 🪟 PowerShell would be `$env:APP_NAME="support-bot"`, but we use Ubuntu.

```bash
echo $APP_NAME
```
Prints it.

```bash
env | grep APP
```
Lists all variables and keeps the ones with APP in the name.

```bash
export APP_NAME=from-the-terminal
```
Changes it.

```bash
python3 -c "from app.settings import APP_NAME; print(APP_NAME)"
```
Our Part 1 code reads `APP_NAME`. It prints `from-the-terminal`: **settings changed without touching the code.** (Needs the venv: see below.)

```bash
unset APP_NAME
```
Removes the variable.

```bash
which python3
```
Which python3 will run? Shows the first match on the PATH.

```bash
echo $PATH
```
The PATH is a list of folders, checked in order.

```bash
source ~/projects/AIxVeda_Week1_Part2_Code/.venv/bin/activate
```
Turns the venv on.

```bash
which python
```
Now it points **inside** `.venv`. That is why the venv works: its folder is first on the PATH.

```bash
deactivate
```
Turns the venv off.

> "command not found" means the program is not in any PATH folder.


## Permissions, processes and sudo

**File permissions**

```bash
ls -l
```
The first column (`-rw-r--r--`) is read / write / execute for owner, group, others.

```bash
echo 'echo "hello from a script"' > run.sh
```
Makes a tiny script.

```bash
./run.sh
```
Fails: **Permission denied**. The file is not executable.

```bash
chmod +x run.sh
```
Makes it executable.

```bash
./run.sh
```
Now it runs.

```bash
rm run.sh
```
Clean up.

```bash
chmod 600 ~/.ssh/id_ed25519
```
Keeps a private key private. SSH refuses keys that other people can read.

**Processes**

```bash
sleep 300 &
```
Starts a harmless background process (sleeps 5 minutes).

```bash
ps aux | grep "sleep 300"
```
Finds it. The number in the second column is the PID.

```bash
kill PID_NUMBER
```
Stops it. Replace `PID_NUMBER` with the number you saw.

```bash
lsof -i :8000
```
Shows which process is using port 8000. Use this when FastAPI says *Address already in use*. (Start a server first to see it.)

**sudo**

```bash
sudo whoami
```
Runs one command as administrator. It prints `root`.

> Rules: use sudo only when needed. **Never `sudo pip install`.**


## SSH and SSH keys

```bash
ssh-keygen -t ed25519 -C "you@example.com"
```
Makes a key pair. Press Enter for the default location. A passphrase is optional but good.

> If you already have a key, do not overwrite it. Use a separate demo key: `ssh-keygen -t ed25519 -C "demo" -f ~/.ssh/demo_key`

```bash
cat ~/.ssh/id_ed25519.pub
```
Prints the **public** key. This one you share (GitHub settings, servers).

```bash
ls -l ~/.ssh
```
Shows both files. The one **without** `.pub` is private and never leaves your machine.

```bash
ssh ubuntu@203.0.113.10
```
Example of logging in to a server (that address is a placeholder, it will not connect). Next week we do this for real with AWS.

```bash
ssh -T git@github.com
```
Tests your key against GitHub, after you added the public key in GitHub settings.

**🍎 Mac only**

```bash
ssh-add --apple-use-keychain ~/.ssh/id_ed25519
```
Saves the passphrase in the keychain.

> 🪟 Windows: your keys live in `~/.ssh` **inside Ubuntu**. That is a different folder from `C:\Users\you\.ssh`.


---

# Git and GitHub


## The Git mental model

Folder: `~/projects/support_bot`. First time on this machine only:

```bash
git config --global user.name "Your Name"
```
Tells Git your name (shown on every commit).

```bash
git config --global user.email "you@example.com"
```
Tells Git your email.

```bash
git config --global init.defaultBranch main
```
New repos start on `main`.

```bash
git config --global core.autocrlf input
```
🪟 Windows: stops line-ending changes showing up as fake edits. Safe on Mac too.

> Working directory → `git add` → staging → `git commit` → local repo → `git push` → GitHub.


## Core commands and good commit messages

Folder: `~/projects/support_bot`

```bash
git init
```
Turns this folder into a Git repository.

```bash
git status
```
What changed? Everything is red (untracked).

```bash
git add app/main.py
```
Stages one file for the next commit.

```bash
git status
```
That one file is now green (staged).

```bash
git add .
```
Stages everything. Careful: this also stages `app.log`, which should not be in Git. We fix that in the .gitignore part. This is why `.gitignore` matters.

```bash
git commit -m "feat: add Part 1 support bot"
```
Saves a commit with a message.

```bash
git log --oneline
```
Shows the history, one line per commit.

```bash
echo "# TODO" >> .env.example
```
Makes a small change to a tracked file.

```bash
git diff
```
Shows exactly what changed.

```bash
git restore .env.example
```
Throws the change away.

> Good messages: `feat: add FAQ search endpoint`, `fix: handle missing faqs.json`. Bad: `stuff`, `changes`, `final final v2`.


## Branches

Folder: `~/projects/support_bot` (after the first commit)

```bash
git switch -c feat/chat-endpoint
```
Makes a new branch and moves onto it.

```bash
git branch
```
Lists branches. The star is where you are.

```bash
git switch main
```
Goes back to main.

```bash
git switch feat/chat-endpoint
```
And back to the feature branch.

> Rule: never commit straight to `main` on a team repo.


## Merging and resolving conflicts

Uses the demo script. It builds a throwaway repo with a conflict.

```bash
cd ~/projects/AIxVeda_Week1_Part2_Code/demo_files
```
Go to the demo folder.

```bash
bash git_conflict_demo.sh
```
Builds the `conflict-demo` repo.

```bash
cd conflict-demo
```
Go into it.

```bash
git merge feat/health-version
```
Git reports **CONFLICT**: both branches changed the same lines.

```bash
cat health.py
```
Shows the `<<<<<<<`, `=======`, `>>>>>>>` markers. Top = yours, bottom = theirs.

> Steps: read both sides, keep the right code, delete the markers, `git add`, `git commit`.

```bash
cat > health.py <<'EOF'
def health():
    return {"status": "healthy", "version": "0.2.0"}
EOF
```
Quick way to write the fixed file (or open it with `code health.py` and edit by hand).

```bash
git add health.py
```
Tells Git the conflict is fixed.

```bash
git commit -m "merge: resolve health conflict"
```
Finishes the merge.

```bash
cd .. && rm -rf conflict-demo
```
Clean up.


## .gitignore and keeping secrets out

Folder: `~/projects/support_bot`

```bash
cat .gitignore
```
Shows what Git ignores.

```bash
printf '*.log\nThumbs.db\n' >> .gitignore
```
Adds log files and a Windows junk file to the ignore list.

```bash
cp .env.example .env
```
Makes our secret file.

```bash
git status
```
`.env` is **not** listed: it is ignored.

```bash
git check-ignore -v .env
```
Proves it: shows which rule ignores `.env`.

```bash
git rm --cached app.log
```
`app.log` was committed earlier. This stops tracking it (the file stays on disk). Now `*.log` keeps it out.

```bash
git commit -am "chore: stop tracking app.log"
```
Saves the clean-up.

```bash
git rm --cached .env
```
If `.env` was ever committed: stops tracking it (the file stays on disk).

> 🚨 Pushed a key? **Rotate it now.** Deleting the commit is not enough, bots scan GitHub within minutes.


## Clone, push, pull and logging in

Folder: `~/projects/support_bot`

```bash
gh auth login
```
Signs in to GitHub. Choose GitHub.com, SSH or HTTPS, and log in with the browser.

```bash
gh auth status
```
Confirms you are signed in.

```bash
git add . && git commit -m "chore: update gitignore"
```
Commit anything pending first.

```bash
gh repo create support-bot --private --source=. --push
```
Creates the GitHub repo and uploads your code in one step.

```bash
git clone git@github.com:YOUR_USERNAME/support-bot.git /tmp/support-bot-clone
```
Downloads a repo (replace `YOUR_USERNAME`). Here into a temporary folder.

```bash
git pull
```
Gets your teammates' changes.

```bash
git push -u origin feat/chat-endpoint
```
Shares your branch. `-u` links it, so later `git push` is enough.

```bash
ssh -T git@github.com
```
Tests the SSH route (needs your public key added in GitHub settings).


## Pull requests and code review

```bash
echo "# Support Bot" > README.md
```
Makes a change worth a PR.

```bash
git add README.md && git commit -m "docs: add README"
```
Commit it (on a feature branch, not main).

```bash
git push -u origin HEAD
```
Pushes the current branch.

```bash
gh pr create --title "docs: add README" --body "Adds setup and run instructions."
```
Opens a pull request.

```bash
gh pr view --web
```
Opens the PR in the browser.

```bash
gh pr list
```
Lists open PRs.

```bash
gh pr merge --squash
```
Merges it (after approval).

```bash
git switch main && git pull
```
Gets the merged result locally.


## README: the client hand-off document

Paste this to create a starter README, then edit it.

```bash
cat > README.md <<'EOF'
# Support Bot

Answers customer questions from an FAQ file.

## Setup
1. Python 3.11 or newer
2. `python3 -m venv .venv && source .venv/bin/activate`
3. `pip install -r requirements.txt`
4. `cp .env.example .env`

## Run
`python -m app.main`

## Test
`pytest -q`
EOF
```
Creates a README with setup, run and test sections.

> Say: when you leave a client, the README is what stays. If they cannot run it from the README, it does not exist.


## Build: your project on GitHub, first PR

Students do these in order, in `~/projects/support_bot`.

```bash
git init && git status
```
1. Start the repo (skip if done). Check `.env` is not listed.

```bash
git add . && git commit -m "feat: add Part 1 support bot"
```
2. First commit.

```bash
gh repo create support-bot --private --source=. --push
```
2. Create the GitHub repo and push.

```bash
git switch -c docs/readme
```
3. New branch for the README.

```bash
git add README.md && git commit -m "docs: add README" && git push -u origin docs/readme
```
3. Commit and push the README.

```bash
gh pr create --fill
```
4. Open the PR. Ask a neighbour to review and approve. Post the link in the class channel.


## Git troubleshooting

Backup.

```bash
gh auth login
```
`Permission denied (publickey)`: sign in again, or add your key to GitHub.

```bash
git pull --rebase
```
`rejected (non-fast-forward)`: get the new commits, then `git push` again.

```bash
git switch -c new-branch
```
Committed to `main` by mistake: make a branch from here and carry on.

```bash
git rm --cached .env
```
Committed `.env`: stop tracking it, add it to `.gitignore`, and **rotate the keys**.


---

# How the Web Works

These use https://httpbin.org, a free test server. If the venue network blocks it, see the last item.


## Client and server

```bash
curl https://httpbin.org/get
```
Your terminal is the **client**. httpbin is the **server**. You get a response back.


## Anatomy of a request and a response

```bash
curl -v https://httpbin.org/get
```
`-v` shows everything. Lines starting `>` are the request (method, path, headers). Lines starting `<` are the response (status, headers).

```bash
curl -i https://httpbin.org/get
```
`-i` shows just the response status and headers, then the body.


## HTTP methods

```bash
curl https://httpbin.org/get
```
GET reads.

```bash
curl -X POST https://httpbin.org/post -H "Content-Type: application/json" -d '{"message": "hello"}'
```
POST sends data.

```bash
curl -X PUT https://httpbin.org/put -d "x=1"
```
PUT replaces.

```bash
curl -X PATCH https://httpbin.org/patch -d "x=2"
```
PATCH changes part.

```bash
curl -X DELETE https://httpbin.org/delete
```
DELETE removes.

```bash
curl -I https://httpbin.org/get
```
HEAD (`-I`): headers only, no body.

```bash
curl -i -X OPTIONS https://httpbin.org/get
```
OPTIONS: asks what is allowed. Browsers do this before CORS requests.


## Status codes

```bash
curl -i https://httpbin.org/status/200
```
200 OK.

```bash
curl -i https://httpbin.org/status/404
```
404: not found (client's fault).

```bash
curl -i https://httpbin.org/status/500
```
500: server error (server's fault).


## The five you'll debug most

```bash
curl -i https://httpbin.org/status/401
```
401: who are you?

```bash
curl -i https://httpbin.org/status/403
```
403: I know you, but no.

```bash
curl -i https://httpbin.org/status/404
```
404: wrong path.

```bash
curl -i https://httpbin.org/status/429
```
429: slow down. (422 you will see from FastAPI later.)


## Headers that matter

```bash
curl -H "Accept: application/json" https://httpbin.org/headers
```
Sends a header. httpbin echoes back the headers it received.

```bash
curl -H "Authorization: Bearer my-token" https://httpbin.org/bearer
```
Authorization header: `authenticated: true`.

```bash
curl https://httpbin.org/bearer
```
Without it: **401**.


## If httpbin.org is blocked (local fallback)

Open **two** terminals.

```bash
cd ~/projects/AIxVeda_Week1_Part2_Code/httpx_demos && python local_flaky_server.py
```
Terminal 1: starts a fake httpbin on port 9000. Leave it running.

```bash
curl -i http://localhost:9000/status/429
```
Terminal 2: use `http://localhost:9000` instead of `https://httpbin.org` (it supports `/json`, `/status/<code>`, `/delay/<n>`, `/flaky`).


---

# REST APIs


## Resources, endpoints and JSON

```bash
curl https://httpbin.org/json
```
A JSON response from a real API.

```bash
curl -s https://httpbin.org/json | python3 -m json.tool
```
Pretty-prints the JSON so it is readable.


## API keys and Bearer tokens

```bash
export API_KEY=demo-secret-123
```
Keeps the key in a variable, not in the command history of a script.

```bash
curl -H "Authorization: Bearer $API_KEY" https://httpbin.org/bearer
```
Sends it as a Bearer token. Every LLM provider next week works exactly like this.

```bash
unset API_KEY
```
Remove it when done.


## Calling APIs with httpx: sync and async

Folder: `~/projects/AIxVeda_Week1_Part2_Code/httpx_demos` (venv on)

```bash
cd ~/projects/AIxVeda_Week1_Part2_Code/httpx_demos
```
Go to the demos.

```bash
python httpx_basics.py
```
Runs one normal call, then three 1-second calls **at once** (about 1 s total, not 3).

```bash
BASE_URL=http://localhost:9000 python httpx_basics.py
```
Same, using the local fallback server.


## Retry with backoff

```bash
python retry_backoff.py
```
Calls a URL that always returns 429, then one that is too slow. Watch the waits grow: 1 s, 2 s, 4 s.

```bash
BASE_URL=http://localhost:9000 python retry_backoff.py
```
Local fallback. Also shows `/flaky`: fails twice, then works on the third try.


## Testing and Debugging APIs

Start the Build 1 API first (keep it running in its own terminal):

```bash
cd ~/projects/AIxVeda_Week1_Part2_Code/builds/build1_api/support_bot && cp -n .env.example .env && uvicorn app.api:app --reload
```
Starts the API on http://localhost:8000. Ctrl+C to stop.


## curl: the universal tester

Run these in a **second** terminal.

```bash
curl http://localhost:8000/health
```
Is it alive?

```bash
curl -i "http://localhost:8000/faqs/search?q=refund"
```
`-i` shows status and headers too. (Quotes are needed on Mac, where `?` means something special.)

```bash
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "refund"}'
```
Sends a chat message. The `\` lets the command continue on the next line.

```bash
curl -X POST http://localhost:8000/chat -H "Content-Type: application/json" -d '{"message": ""}'
```
Empty message: FastAPI answers **422** and explains why, with no validation code from us.


## curl on Windows and Mac

> 🪟 Ubuntu and 🍎 Mac: same commands as above.

**🪟 Only if someone is in PowerShell**

```bash
curl.exe http://localhost:8000/health
```
In PowerShell, `curl` is not curl. Type `curl.exe`.

```bash
curl.exe -X POST http://localhost:8000/chat -H "Content-Type: application/json" -d '{\"message\": \"refund\"}'
```
PowerShell needs the quotes escaped like this. Easier: switch to Ubuntu.


## Swagger UI at /docs

```bash
open http://localhost:8000/docs
```
🍎 Mac: opens the docs in the browser.

```bash
explorer.exe http://localhost:8000/docs
```
🪟 Windows: opens it in the browser. (Or just type the address.)

> Also show: `http://localhost:8000/redoc` (read-only version) and `http://localhost:8000/openapi.json` (the raw schema).

> In /docs: open POST /chat → **Try it out** → body `{"message": "refund"}` → Execute.


## Postman

Files are in `~/projects/AIxVeda_Week1_Part2_Code/postman`

```bash
explorer.exe postman
```
🪟 Opens the postman folder (run from the pack folder).

```bash
open postman
```
🍎 Opens the postman folder (run from the pack folder).

> In Postman: **Import** → pick both JSON files → top right choose the **local** environment → open the collection → **Run**.


## A Postman test script

> Open any request → **Scripts / Tests** tab. The scripts are already inside the collection. Show `status is 200` and `reply is a non-empty string`.


## Smoke testing with a coding agent

```bash
cd ~/projects/AIxVeda_Week1_Part2_Code/builds/build2_wire/support_bot
```
Go to the finished project.

```bash
pytest -q
```
Runs the example smoke tests (10 tests).

```bash
cat ~/projects/AIxVeda_Week1_Part2_Code/prompts/smoke_test_prompt.md
```
Shows the prompt to paste into Claude Code or Cursor.

```bash
claude
```
Starts Claude Code in this folder. Paste the prompt, then **review what it wrote** with the checklist.

```bash
cursor .
```
Or open the folder in Cursor.


---

# FastAPI Backend

Stop any server still running (Ctrl+C) before each new one. Venv must be on.


## Hello, FastAPI

```bash
cd ~/projects/AIxVeda_Week1_Part2_Code/slide_demos
```
Go to the slide demos.

```bash
uvicorn hello_fastapi:app --reload
```
Starts the server. `--reload` restarts it when you save a file.

```bash
curl http://localhost:8000/health
```
In another terminal: calls it.

> Open http://localhost:8000/docs. The page is generated from the code.


## Routes, path and query parameters

```bash
uvicorn routes_params:app --reload
```
Starts the demo with both kinds of parameter.

```bash
curl http://localhost:8000/faqs/3
```
Path parameter: one specific FAQ.

```bash
curl -i http://localhost:8000/faqs/abc
```
`abc` is not a number: **422**.

```bash
curl "http://localhost:8000/faqs/search?q=refund&limit=1"
```
Query parameters: filter and limit.

> Gotcha: open `routes_params.py`, move the `/faqs/search` route **below** `/faqs/{faq_id}`, save, and call the search again. It breaks because "search" is read as an ID.


## Request and response models

```bash
uvicorn models_chat:app --reload
```
Starts the demo.

```bash
curl -X POST http://localhost:8000/chat -H "Content-Type: application/json" -d '{"message": "refund"}'
```
Valid request.

```bash
curl -X POST http://localhost:8000/chat -H "Content-Type: application/json" -d '{"message": ""}'
```
Invalid: **422** with a clear `detail`.


## Build: the Support Bot API

Students build it. This is the finished version to check against.

```bash
cd ~/projects/AIxVeda_Week1_Part2_Code/builds/build1_api/support_bot
```
Go to the Build 1 solution.

```bash
cp -n .env.example .env
```
Makes `.env` if it does not exist.

```bash
uvicorn app.api:app --reload
```
Runs it. Test in `/docs` and with curl.

```bash
curl -X POST http://localhost:8000/chat -H "Content-Type: application/json" -d '{"message": "refund"}'
```
Expected: a reply and `"sources": [1]`.

> Students add FastAPI to their own project with: `pip install fastapi uvicorn` (or `uv add fastapi uvicorn`).


## Dependency injection and settings

```bash
cd ~/projects/AIxVeda_Week1_Part2_Code/slide_demos
```
Slide demos folder.

```bash
uvicorn di_settings:app --reload
```
Runs it.

```bash
curl http://localhost:8000/info
```
Shows `support-bot`.

```bash
APP_NAME=demo-bot uvicorn di_settings:app --reload
```
Restart with a different setting (Ubuntu / Mac). `/info` now shows `demo-bot`. The code did not change.


## Middleware: code that wraps every request

```bash
uvicorn middleware_demo:app --reload
```
Runs it. Watch the terminal where uvicorn is running.

```bash
curl http://localhost:8000/health
```
Each call prints a line like `[a1b2c3d4] GET /health 200 3ms`.


## CORS

```bash
curl -i -H "Origin: http://localhost:8501" http://localhost:8000/health
```
An allowed origin: the response has `access-control-allow-origin`.

```bash
curl -i -H "Origin: http://evil.example" http://localhost:8000/health
```
A different origin: that header is **missing**. Browsers would block this call. curl ignores CORS, which is why a browser error can appear when curl works.


## Request IDs and timing

```bash
curl -i http://localhost:8000/health
```
Look for `x-request-id` in the headers. The same id is printed in the server log. Use it to find one request in thousands.


## Streaming responses

```bash
cd ~/projects/AIxVeda_Week1_Part2_Code/slide_demos && uvicorn sse_stream:app --reload
```
Starts the streaming demo.

```bash
curl -N "http://localhost:8000/chat/stream?q=order"
```
`-N` = do not buffer. Words arrive one at a time. Compare with `curl` without `-N`.


## Background tasks

```bash
uvicorn background_tasks:app --reload
```
Starts it.

```bash
curl -X POST http://localhost:8000/chat -H "Content-Type: application/json" -d '{"message": "hi"}'
```
You get the reply first. The server terminal prints the `[background]` line **after**.


## Project structure for a backend

```bash
cd ~/projects/AIxVeda_Week1_Part2_Code/builds/build2_wire/support_bot
```
Finished project.

```bash
find app -name "*.py" | sort
```
Lists all Python files so you can show the structure.

```bash
tree app -I __pycache__
```
Same as a tree (needs `tree` installed, see setup).


## Build: wire it up properly

Finished version check.

```bash
cd ~/projects/AIxVeda_Week1_Part2_Code/builds/build2_wire/support_bot
```
Go to the Build 2 solution.

```bash
cp -n .env.example .env
```
Make `.env`.

```bash
uvicorn app.main:app --reload
```
Runs the finished API. Every request prints a line like `[a1b2c3d4] POST /chat 200 4ms`.

```bash
curl -N "http://localhost:8000/chat/stream?q=refund"
```
Streaming endpoint.

```bash
cat logs/conversations.log
```
After a few `/chat` calls: the background task wrote these lines.

```bash
pytest -q
```
Runs the smoke tests.


## FastAPI troubleshooting

```bash
lsof -i :8000
```
`Address already in use`: shows who is using port 8000. Note the PID.

```bash
kill PID_NUMBER
```
Stops that process (replace with the PID).

```bash
uvicorn app.main:app --reload --port 8001
```
Or just use another port.

> `ModuleNotFoundError: app` → run uvicorn from the project root (the folder that contains `app/`).

> 422 you did not expect → read the `detail` field. It names the field and the problem.


## Wrap-up

```bash
gh pr merge --squash
```
Merge your PR (homework).

```bash
git switch main && git pull
```
Get the merged code.

```bash
pytest -q
```
Run the tests again after adding your own endpoint.


## Backup: Windows PowerShell cheat sheet

Only if Ubuntu (WSL) does not work.

```bash
dir
```
Same as `ls -la`.

```bash
Get-Content file.txt
```
Same as `cat file.txt`.

```bash
.venv\Scripts\Activate.ps1
```
Turns on the venv. First time you may need: `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`.

```bash
$env:APP_NAME = "x"
```
Same as `export APP_NAME=x`.

```bash
where.exe python
```
Same as `which python`.

```bash
curl.exe http://localhost:8000/health
```
Real curl (plain `curl` is a different command in PowerShell).

```bash
netstat -ano | findstr :8000
```
Finds what uses port 8000 (like `lsof -i :8000`).

```bash
taskkill /PID PID_NUMBER /F
```
Stops it (like `kill`).
