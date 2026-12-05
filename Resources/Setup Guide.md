<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../assets/coral-petal-ai-academy-dark.svg">
    <img alt="Coral Petal AI Academy" src="../assets/coral-petal-ai-academy-light.svg" width="320">
  </picture>
</p>

# Setup Guide: Mac and Windows

**Statistics for Data Science: Nexa Mart** · Lesson 1.3

Every step of Lesson 1.3, on a Mac and on Windows, in the same order as the video. Keep this guide open beside
VS Code as you follow along. Where the two systems differ, you'll see a **Mac** and a **Windows** version: follow
yours.

| # | Section | Lesson |
|---|---|---|
| 1 | [Before you start](#1-before-you-start) | 1.3.2 |
| 2 | [Install the toolkit](#2-install-the-toolkit) | 1.3.3 |
| 3 | [Notebooks: VS Code or Google Colab](#3-notebooks-vs-code-or-google-colab) | 1.3.4 |
| 4 | [Git and GitHub](#4-git-and-github) | 1.3.5 |
| 5 | [Fork and clone the repository](#5-fork-and-clone-the-repository) | 1.3.6 |
| 6 | [Connect to GitHub securely](#6-connect-to-github-securely) | 1.3.7 |
| 7 | [Your virtual environment](#7-your-virtual-environment) | 1.3.8 |
| 8 | [The three golden rules](#8-the-three-golden-rules) | 1.3.9 |
| 9 | [Your first push](#9-your-first-push) | 1.3.10 |
| 10 | [Keep your fork up to date](#10-keep-your-fork-up-to-date) | Any time |
| 11 | [The Google Colab path](#11-the-google-colab-path) | 1.3.4 |
| 12 | [Troubleshooting](#12-troubleshooting) | Any time |
| 13 | [Still stuck?](#13-still-stuck) | Any time |

## 1. Before you start

You need:

- A Mac or a Windows PC where you're allowed to install software. If you can't install software, for example on a
  work laptop, use [the Google Colab path](#11-the-google-colab-path) instead.
- About 3 GB of free disk space, for the tools, the course packages and the Nexa Mart data.
- About an hour, and an internet connection.

> [!NOTE]
> The **Windows** commands are for PowerShell, the standard terminal in VS Code on Windows. The **Mac** commands work
> in any Mac terminal: the one in VS Code, or the Terminal app.

## 2. Install the toolkit

### 2.1 Python 3.12

The program uses Python 3.12. The newest Python 3.12 with installers is 3.12.10, so download it from its own page,
not from the main download button on python.org, which offers a newer version:
[python.org/downloads/release/python-31210](https://www.python.org/downloads/release/python-31210/).

**Windows**

1. Under **Files**, download **Windows installer (64-bit)**. Use it on every Windows PC, including Windows on Arm
   laptops: some course packages have no Arm builds for Python 3.12.
2. Open the downloaded file. On the first screen, tick **Add python.exe to PATH**. It saves a lot of trouble later.
3. Click **Install Now**, wait for it to finish, then click **Close**.

**Mac**

1. Under **Files**, download **macOS 64-bit universal2 installer**. It works on every Mac, Apple silicon or Intel.
2. Open the downloaded file and click through the steps (**Continue**, **Agree**, **Install**). Type your Mac password
   when asked.
3. When it finishes, close the installer.

### 2.2 VS Code

1. Download VS Code from [code.visualstudio.com](https://code.visualstudio.com).
   - **Windows:** open the installer, accept the agreement and keep the default options.
   - **Mac:** open the download, then drag **Visual Studio Code** into your **Applications** folder.
2. Open VS Code and click the **Extensions** icon on the left (or press Ctrl+Shift+X on Windows, Shift+Command+X on
   Mac).
3. Search for **Python** and install the one by **Microsoft**. Then search for **Jupyter** and install the one by
   **Microsoft**. VS Code may add a few helper extensions with them, such as Pylance. That's expected.

### 2.3 Git

**Windows**

1. Go to [git-scm.com/download/win](https://git-scm.com/download/win) and click **Click here to download**.
2. Open the installer and keep the default options: click **Next** on every screen, then **Install** and **Finish**.
   The defaults include **Git Credential Manager**, which signs you in to GitHub later
   ([section 6](#6-connect-to-github-securely)).

**Mac**

1. Open a terminal (in VS Code: **Terminal → New Terminal**) and type:

   ```bash
   git --version
   ```

2. If you see a version number, Git is ready. If not, your Mac offers to install the **command line developer
   tools**: click **Install** (not **Get Xcode**), agree to the license and wait a few minutes. Then run
   `git --version` again.

### 2.4 The terminal, and a quick check

The terminal is where you type commands. In VS Code, choose **Terminal → New Terminal**: it opens at the bottom of
the window. The basics:

- Type a command and press **Enter** to run it.
- `pwd` shows the folder you're in, `ls` lists what's inside it, `cd foldername` goes into a folder and `cd ..`
  goes up one level.
- **Tab** completes file and folder names. The **Up arrow** brings back your last command.
- **Ctrl+C** stops a command that's running (on a Mac too). To paste, press Ctrl+V on Windows, Command+V on Mac.

Now check your tools:

**Windows**

```powershell
python --version
git --version
```

**Mac**

```bash
python3 --version
git --version
```

If you see `Python 3.12.10` and a Git version number, you're ready. Another Python version, or "Python was not
found"? See [Troubleshooting](#121-installing).

> [!TIP]
> Installed Python or Git while VS Code was open? Close VS Code completely and open it again, so its terminal can
> find them.

### 2.5 Your GitHub account

1. Go to [github.com/signup](https://github.com/signup) and follow the steps. Use an email address you check: GitHub
   sends a code to verify it.
2. Choose your username carefully. Your fork becomes your portfolio, and future employers will see it. Your own
   name, or close to it, works well.

> [!TIP]
> GitHub may ask you to turn on two-factor authentication. It's worth it: follow GitHub's steps, with an
> authenticator app on your phone.

## 3. Notebooks: VS Code or Google Colab

Our main path is Jupyter notebooks inside VS Code. The Jupyter extension from step 2.2 runs them, and in
[section 7](#7-your-virtual-environment) you'll connect them to the course packages.

If you can't install software on your computer, use Google Colab in your web browser instead. Create your GitHub
account (step 2.5) and your fork (step 5.2), then follow [the Google Colab path](#11-the-google-colab-path).

## 4. Git and GitHub

### 4.1 The six commands

| # | Command | What it does |
|---|---|---|
| 1 | `git clone` | Copies a repository to your computer |
| 2 | `git status` | Shows what has changed |
| 3 | `git add` | Chooses the changes to save |
| 4 | `git commit -m "message"` | Saves them, with a short message |
| 5 | `git push` | Uploads your commits to GitHub |
| 6 | `git pull` | Downloads the latest changes |

### 4.2 Tell Git who you are

Once per computer, before your first commit, type these two commands in the terminal, with your own name and the
email address you used for GitHub. They're the same on Mac and Windows.

```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

Check them with `git config --global --list`.

> [!TIP]
> Your fork is public, and so is the email address in your commits. To keep yours private, open **Settings →
> Emails** on GitHub and tick **Keep my email addresses private**. GitHub then shows you a private address that ends
> in `@users.noreply.github.com`: use it in the second command.

## 5. Fork and clone the repository

### 5.1 Choose a folder outside OneDrive, iCloud and Dropbox

Keep your project in a plain folder on your computer, never inside a folder that syncs to the cloud, such as
OneDrive, iCloud Drive, Dropbox or Google Drive. Sync apps lock and rewrite files while Git and Python use them,
which can break your repository and your virtual environment, and they would upload about 1 GB of packages and data.

Watch out for Desktop and Documents: OneDrive often syncs them on Windows, and iCloud can sync them on a Mac. A
`projects` folder in your home folder is outside all of them. Create it and go there:

**Windows**

```powershell
mkdir $HOME\projects
cd $HOME\projects
```

**Mac**

```bash
mkdir ~/projects
cd ~/projects
```

### 5.2 Fork

1. Open our team's repository:
   [github.com/CoralPetalAI/Statistics-for-Data-Science](https://github.com/CoralPetalAI/Statistics-for-Data-Science)
   (the link is also in the lesson's resources).
2. Click **Fork** at the top right. Keep the defaults and click **Create fork**.

Your own copy now lives at `github.com/YOUR-USERNAME/Statistics-for-Data-Science`, where `YOUR-USERNAME` is your
GitHub username.

### 5.3 Clone

1. On your fork's page, click the green **Code** button. On the **HTTPS** tab, click the copy icon next to the link.
2. In the VS Code terminal, inside your `projects` folder, type `git clone`, a space, paste the link and press
   **Enter**:

   ```bash
   git clone https://github.com/YOUR-USERNAME/Statistics-for-Data-Science.git
   ```

The link must show your username, not `CoralPetalAI`: you can only push to your own fork.

### 5.4 Open it in VS Code

1. Choose **File → Open Folder…**, select the `Statistics-for-Data-Science` folder inside `projects` and open it.
2. If VS Code asks **Do you trust the authors of the files in this folder?**, click **Yes, I trust the authors**:
   it's our team's repository.
3. Open a new terminal (**Terminal → New Terminal**). It starts inside your project folder. Check with:

   ```bash
   git status
   ```

   ```text
   On branch main
   Your branch is up to date with 'origin/main'.

   nothing to commit, working tree clean
   ```

From now on, run the commands for this program in a terminal opened like this, inside your project folder.

## 6. Connect to GitHub securely

Before you can upload anything, GitHub needs to know it's really you, and your normal GitHub password won't work
here. You connect once, at your first push ([section 9](#9-your-first-push)).

### 6.1 Windows: sign in through your browser

The first time you push, a **Connect to GitHub** window opens.

1. Click **Sign in with your browser**.
2. Sign in to GitHub in your browser, and authorize Git Credential Manager when GitHub asks.
3. Go back to VS Code: the push finishes. Windows remembers the sign-in for next time.

### 6.2 Mac: a personal access token

A personal access token is like a special password, just for Git. Create one before your first push:

1. On GitHub, click your profile picture at the top right, then **Settings**.
2. In the left sidebar, click **Developer settings**, then **Personal access tokens**, then **Fine-grained tokens**,
   then **Generate new token**.
3. Fill in the form:
   - **Token name:** for example, `My Mac`.
   - **Expiration:** choose a date about six months away (**Custom**), so the token lasts through the program.
   - **Repository access:** choose **Only select repositories**, then your `Statistics-for-Data-Science` fork.
   - **Permissions:** give **Contents** the access **Read and write**.
4. Click **Generate token**, and copy the token straight away: GitHub shows it only once.

[This link](https://github.com/settings/personal-access-tokens/new?name=My+Mac&expires_in=180&contents=write) is a
shortcut: it opens the form with the name, a 180-day expiration and the **Contents** permission already filled in.
You still choose your fork under **Repository access**.

When Git asks for your username and password, type your GitHub username, then paste the token as the password and
press **Enter**. Nothing appears while you paste: that's normal. Your Mac remembers the token in its keychain.

```text
Username for 'https://github.com': YOUR-USERNAME
Password for 'https://YOUR-USERNAME@github.com':
```

> [!NOTE]
> When you push from VS Code, VS Code may offer to sign you in to GitHub through your browser instead. That works
> too: click **Allow** and sign in. To use your token, click **Cancel**: VS Code then asks for your username and
> password at the top of its window.

### 6.3 Keep your token private

Treat your token exactly like a password. Never share it, and never put it in your code or a notebook. If it ever
leaks, delete it on the same GitHub page and create a new one.

### 6.4 Optional: SSH keys

SSH keys are a third way to connect, on Mac or Windows. Run these commands in a terminal on a Mac; on Windows, use
**Git Bash** (it came with Git; find it in the Start menu).

1. Create a key, with your GitHub email address. Press **Enter** to accept the file name, then type a passphrase
   twice:

   ```bash
   ssh-keygen -t ed25519 -C "you@example.com"
   ```

2. Copy the public key: `pbcopy < ~/.ssh/id_ed25519.pub` on a Mac, `clip < ~/.ssh/id_ed25519.pub` in Git Bash.
3. On GitHub, open **Settings → SSH and GPG keys → New SSH key**. Give it a title, paste the key and click
   **Add SSH key**.
4. Test the connection. Type `yes` if asked whether to continue connecting:

   ```bash
   ssh -T git@github.com
   ```

   You should see:

   ```text
   Hi YOUR-USERNAME! You've successfully authenticated, but GitHub does not provide shell access.
   ```

5. Switch your project to SSH. In your project folder:

   ```bash
   git remote set-url origin git@github.com:YOUR-USERNAME/Statistics-for-Data-Science.git
   ```

Git asks for your passphrase when you push. To have your computer remember it, see GitHub's guide
[Generating a new SSH key and adding it to the ssh-agent](https://docs.github.com/en/authentication/connecting-to-github-with-ssh/generating-a-new-ssh-key-and-adding-it-to-the-ssh-agent).

## 7. Your virtual environment

A virtual environment gives your project its own private box of packages, in a folder called `.venv`. The
`requirements.txt` file lists the exact version of every package, and that's how every student ends up with exactly
the same Nexa Mart data.

### 7.1 Create and activate it

In the VS Code terminal, inside your project folder:

**Windows**

```powershell
python -m venv .venv
.venv\Scripts\activate
```

**Mac**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

When it works, your terminal line starts with `(.venv)`. If VS Code asks whether to select the new environment for
your workspace folder, click **Yes**.

> [!IMPORTANT]
> Create the environment with Python 3.12. If your check in step 2.4 showed another version, use
> `py -3.12 -m venv .venv` on Windows or `python3.12 -m venv .venv` on a Mac. Then activate it as above.

Every new terminal needs the environment. VS Code usually activates it for you; if you don't see `(.venv)`, run the
activate command again.

### 7.2 If Windows blocks the activate command

If PowerShell says that `Activate.ps1` cannot be loaded because running scripts is disabled on this system, run this
once:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

Answer `Y` if asked, then run `.venv\Scripts\activate` again. This lets your Windows account run scripts made on your
own computer, such as this one, while scripts downloaded from the internet still need a signature.

Not allowed to change it, for example on a work laptop? Use Command Prompt instead: in the terminal panel, click the
down arrow next to **+**, choose **Command Prompt** and run `.venv\Scripts\activate` there.

### 7.3 Install the packages

With `(.venv)` showing:

```bash
pip install -r requirements.txt
```

It takes a minute or two and ends with `Successfully installed …`. If pip adds a notice that a new release of pip is
available, you can ignore it.

### 7.4 Use it in notebooks

1. Open the Command Palette (Ctrl+Shift+P on Windows, Shift+Command+P on Mac) and run
   **Create: New Jupyter Notebook**.
2. Click **Select Kernel** at the top right, then **Python Environments…**, then **.venv**.
3. In the first cell, type these two lines and press Shift+Enter:

   ```python
   import pandas as pd
   pd.__version__
   ```

   You should see `'2.3.2'`, the version in `requirements.txt`. Close the notebook without saving: you'll create
   your first real notebook in Lesson 1.4.

Coming next, in Lesson 1.4: `python generate_data.py` creates Nexa Mart's data and `python validate_data.py` proves
it's identical to everyone else's. If they don't match, see [Troubleshooting](#125-generating-and-checking-the-data).

## 8. The three golden rules

1. **Never push data.** Data can be private, and it's often far too big. The project's `.gitignore` file already
   tells Git to ignore the `Datasets/` folder and data files such as `*.csv`. Don't change it, and never force data
   in with `git add -f`.
2. **Never commit passwords, tokens or keys.** Once they're on GitHub, assume the whole world can see them.
3. **Write commit messages that explain what you changed.** `Add sales by region chart`, not `update` or `stuff`.

And one habit: before every commit, run `git status` and check what's about to be saved. No data, and no passwords,
tokens or keys.

## 9. Your first push

### 9.1 Make a change

In VS Code's Explorer, click the **New Folder** icon and name the folder `notes`. Then right-click `notes`, choose
**New File…** and name it `about_me.md`. Write three lines: your name, your role at Coral Petal AI, and one thing
you're hoping to learn in this program. For example:

```markdown
- Name: Your Name
- Role: Data Scientist, Coral Petal AI
- I want to learn: how to tell a real change from random noise
```

Save the file (Ctrl+S on Windows, Command+S on Mac).

### 9.2 Check, add, commit and push

```bash
git status
git add notes/about_me.md
git commit -m "Add my introduction note"
git push
```

`git status` lists your new `notes/` folder under **Untracked files**. The first time you push, GitHub asks you to
sign in, as you set up in [section 6](#6-connect-to-github-securely). The push ends with a line like
`main -> main`.

### 9.3 See it on GitHub

Open your fork on GitHub and refresh the page. Your `notes` folder is there, with your message
**Add my introduction note**. That's your first commit, safely online.

### 9.4 The same with a few clicks: Source Control

VS Code can do all of this in its **Source Control** panel (the icon on the left, or Ctrl+Shift+G on Windows,
Control+Shift+G on Mac). Use whichever you prefer.

| # | In Source Control | The command behind it |
|---|---|---|
| 1 | Hover over a file under **Changes** and click **+** (Stage Changes) | `git add` |
| 2 | Type a message in the box and click **Commit** | `git commit -m "…"` |
| 3 | Click **Sync Changes** (if VS Code asks to confirm, click **OK**) | `git pull`, then `git push` |

The **Changes** list is your `git status`: check it before every commit.

## 10. Keep your fork up to date

We may update the team repository during the program, for example with new resources. To bring the updates into
your fork and onto your computer:

1. Commit and push your own work first.
2. On your fork's GitHub page, click **Sync fork**, then **Update branch**.
3. In the VS Code terminal, run `git pull`.

> [!WARNING]
> If GitHub ever offers to discard your commits while syncing, don't: that would delete your work. Ask in the Slack
> community instead.

## 11. The Google Colab path

Use this path only if you can't install software. Colab runs notebooks in your web browser on a Google computer:
there's nothing to install, but your files there disappear when the session ends, so each session starts with a
setup cell. You need a Google account, your GitHub account (step 2.5) and your fork (step 5.2).

### 11.1 Set up a session

1. Go to [colab.research.google.com](https://colab.research.google.com), sign in with your Google account and click
   **New notebook**.
2. In the first cell, type these lines, with your GitHub username, and press Shift+Enter:

   ```python
   %cd /content
   !git clone https://github.com/YOUR-USERNAME/Statistics-for-Data-Science.git
   %cd /content/Statistics-for-Data-Science
   !grep -v ipykernel requirements.txt > /tmp/colab-requirements.txt
   !pip install -q -r /tmp/colab-requirements.txt
   !python generate_data.py
   !python validate_data.py
   ```

   It takes a few minutes and ends with `All files match. Your data is identical to everyone else's.` The `grep`
   line leaves out `ipykernel`, the one package Colab looks after itself.
3. Choose **Runtime → Restart session** (or click **Restart session** if Colab offers it), so your notebook uses the
   course's package versions.
4. After every restart, run this second cell:

   ```python
   %cd /content/Statistics-for-Data-Science
   !mkdir -p notebooks
   %cd notebooks
   ```

Now the lesson code works as shown, for example the four lines that connect to the data in Lesson 1.4. For project
work, use `projects/p1` (to `p5`) instead of `notebooks` in the second cell.

### 11.2 Save your work and push it to your fork

- Colab saves your notebook in your Google Drive, in the **Colab Notebooks** folder.
- To put a notebook in your fork, choose **File → Save a copy in GitHub**. The first time, Colab asks to connect to
  your GitHub account: allow it. Choose your `Statistics-for-Data-Science` repository and the `main` branch, type the
  file path (for example `notebooks/1.4_sql_basics.ipynb`), write a meaningful commit message and click **OK**.
- Your first push (Lesson 1.3.10): on your fork's GitHub page, click **Add file → Create new file**. Type
  `notes/about_me.md` as the name (the `/` creates the folder), write your three lines, click **Commit changes…**,
  enter `Add my introduction note` and click **Commit changes**.
- Don't run `git push` in Colab: it would need your token inside the notebook, and tokens never go in code.

Colab deletes a session's files when it's idle for a while, and after a maximum time even when it isn't. Then run
both cells again.

## 12. Troubleshooting

Find your problem below. Copy error messages exactly when you search for them or ask for help.

### 12.1 Installing

- **Windows: `python --version` says "Python was not found", or opens the Microsoft Store.** The **Add python.exe to
  PATH** box wasn't ticked. Open the Python installer again, choose **Modify**, click **Next**, tick **Add Python to
  environment variables** and click **Install**. Then close VS Code completely and open it again. Until then,
  `py -3.12` works wherever this guide says `python`.
- **`python --version` (or `python3 --version` on a Mac) shows another version, such as 3.13 or 3.9.** You have more
  than one Python. Create your environment with Python 3.12 by name: `py -3.12 -m venv .venv` on Windows,
  `python3.12 -m venv .venv` on a Mac (step 7.1). Inside the active environment, `python` is then 3.12.
- **Windows: `git` is not recognized.** Close VS Code completely after installing Git and open it again.

### 12.2 Git and GitHub

- **`fatal: not a git repository`.** The terminal isn't in your project folder. Open the folder with **File → Open
  Folder…** and a new terminal (step 5.4).
- **`Author identity unknown` when you commit.** Run the two `git config` commands in step 4.2, then commit again.
- **Mac: `fatal: Authentication failed`.** Git got your GitHub password, or an old token. Paste a token, not your
  password (step 6.2). If an expired token is stored, remove it: open **Keychain Access** (search for it with
  Spotlight), search for `github.com`, delete its **Internet password** entry and push again.
- **`Permission to CoralPetalAI/Statistics-for-Data-Science.git denied`.** You cloned the team repository, not your
  fork. Point your project at your fork, check it, and push again:

  ```bash
  git remote set-url origin https://github.com/YOUR-USERNAME/Statistics-for-Data-Science.git
  git remote -v
  ```

- **Mac: `Permission to YOUR-USERNAME/Statistics-for-Data-Science.git denied`.** Your token can't write to your
  fork. Create a new one with your fork under **Repository access** and **Contents** set to **Read and write**
  (step 6.2), then remove the old one from Keychain Access as above.
- **`GH007: Your push would publish a private email address`.** Copy the private address GitHub shows under
  **Settings → Emails** (it ends in `@users.noreply.github.com`), then redo your last commit with it and push:

  ```bash
  git config --global user.email "YOUR-NOREPLY-ADDRESS"
  git commit --amend --reset-author --no-edit
  git push
  ```

- **`Updates were rejected because the remote contains work that you do not have locally`, or `fatal: Need to
  specify how to reconcile divergent branches`.** Your fork has commits your computer doesn't, for example after
  **Sync fork**. Bring them in, then push:

  ```bash
  git pull --no-rebase --no-edit
  git push
  ```

- **A screen full of `~` lines appears after a Git command.** Git opened its text editor (Vim) for a message. Type
  `:wq` and press **Enter** to save it and close the editor.

### 12.3 Virtual environment and packages

- **Windows: "running scripts is disabled on this system" when you activate.** See step 7.2.
- **No `(.venv)` at the start of the terminal line.** Run the activate command again (step 7.1).
- **`pip install` fails, or says `No matching distribution found`.** The environment uses the wrong Python. With
  `(.venv)` showing, run `python --version`: it must say 3.12 (3.13 also works). If not, delete the `.venv` folder
  (right-click it in VS Code's Explorer, then **Delete**), create it again with Python 3.12 (step 7.1), activate it
  and install again. On Windows on Arm, install Python with the **Windows installer (64-bit)** first.
- **pip reports SSL, certificate or proxy errors.** A company network is blocking the download. Try another network,
  or use the Google Colab path.

### 12.4 Notebooks

- **`.venv` isn't in the Select Kernel list.** Check that you opened the project folder itself (**File → Open
  Folder…**). Then open the Command Palette, run **Developer: Reload Window**, and try **Select Kernel** again.
- **`ModuleNotFoundError: No module named 'pandas'`, or `'duckdb'`.** The notebook uses another Python. Click the
  kernel name at the top right and choose **.venv**.
- **`No module named 'nexa'`, or `FileNotFoundError` for a file in `../Datasets/`.** Save your notebook in the
  `notebooks` folder first: the paths in the lessons start from the notebook's folder. Project notebooks go in
  `projects/p1` to `projects/p5`, with `../../` instead of `../`.
- **`No CSV files in … Datasets`.** Create the data first: `python generate_data.py` (Lesson 1.4).

### 12.5 Generating and checking the data

- **`Python 3.X is not supported by the data generator`.** Your environment isn't Python 3.12 (or 3.13). Create it
  again with Python 3.12 (step 7.1).
- **`validate_data.py` reports `MISMATCH`, or a `WARNING` about a package version.** It's almost always a package
  version. With `(.venv)` showing, run:

  ```bash
  pip install -r requirements.txt
  python generate_data.py
  python validate_data.py
  ```

  Run `generate_data.py` without options: everyone's data uses the default seed and scale. A warning that you
  generated another seed or scale means you added an option.
- **A file shows `MISMATCH (content differs)` after you opened it in Excel or another program.** Never edit or
  re-save the files in `Datasets`. Run `python generate_data.py` again to rebuild them.
- **`Data folder not found`, or `can't open file … generate_data.py`.** Run the commands from your project folder,
  and generate the data before you validate it.
- **Generating stops with a memory error.** It needs about 1 GB of free memory. Close other apps and run it again.
- **`git status` lists data files.** Don't commit them. Put the original `.gitignore` back with
  `git restore .gitignore`, then run `git status` again.

### 12.6 Google Colab

- **`No module named 'nexa'`, or `FileNotFoundError`.** After a restart, run the second cell again. In a new
  session, run both cells again: Colab deletes your files when a session ends.
- **`fatal: destination path 'Statistics-for-Data-Science' already exists`.** You ran the first cell twice in one
  session. That's fine: carry on.
- **Red `ERROR: pip's dependency resolver` lines during the install.** Some of Colab's own packages want other
  versions. That's expected, as long as `validate_data.py` ends with `All files match`.
- **`Python 3.X is not supported by the data generator`.** Colab has moved to a newer Python than the data scripts
  support. Ask in the Slack community.

## 13. Still stuck?

You're never on your own:

- **Petal Agents:** ask them on your student dashboard.
- **Slack community:** post your question there.
- **1:1 sessions:** book a session with a Coral Petal AI instructor.

When you ask, say whether you're on a Mac or Windows, and include the command you ran, the full error message (or a
screenshot), and the output of `python --version`.

---

<sub>Coral Petal AI™ Academy · Statistics for Data Science: Nexa Mart · Setup Guide: Mac and Windows</sub>
