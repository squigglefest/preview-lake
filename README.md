# Type a name for your real estate test site

Have Virtual Results approve your GitHub owner once. Use a public, non-fork repo beginning with preview-. Download https://t.vrcp.net/preview-kit.zip and extract the entire ZIP. The hidden .github directory publishes the sites you choose. Only use fictional content. Anyone can view these static sites.

Run `python3 choose.py` and type a name when asked, or pass it directly, for example `python3 choose.py willow`. To select the open house template, use `python3 choose.py meadow --template open-house`. Existing websites stay in place. Edit public/NAME/index.html. Use relative assets, lowercase letters and single hyphens, up to 47 characters. Never include digits. The website address is https://NAME.t.vrcp.net/. The repository name can include numbers.

The availability check is advisory. The first successful import reserves the name for that repo. If it is already taken, choose a different one. Repeated imports by the same repo can update it. Removing a site does not release a name to a stranger. Ask Virtual Results for an intentional transfer. Do not add shared cookies or collect real leads.

For a coding agent with GitHub CLI signed in, run in the extracted folder after choosing a name, using a fresh public repo you have permission to create:

```sh
owner=$(gh api user --jq .login)
repo=preview-homes
python3 check.py
git init -b main
git add .github/workflows/publish.yml choose.py check.py public templates README.md
git commit -m "Publish real estate preview"
gh repo create "$owner/$repo" --public
git remote add origin "https://github.com/$owner/$repo.git"
git -c 'credential.helper=!gh auth git-credential' push -u origin main
```

The Actions job publishes public/ to platinum-static. On a push to main, GitHub notifies Platinum immediately after validation and publication. GitHub runner queues and the import still take time. A scheduled check every 15 minutes recovers missed notifications. Compare /platinum-owner.txt on your chosen hostname to the letter r followed by the numeric GitHub repo ID, and /revision.txt to the platinum-static commit. Only share your short URL after you verify both and open the website. A different owner means you must rename that public folder and push again.

Keep the published tree within 100 MiB and 5,000 entries. Revert a commit on main to roll back. Removing the repository or making it private may leave the last version live. Ask Virtual Results for removal when retiring a project.
