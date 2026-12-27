# Publish real estate demo sites from your own GitHub account

This starter publishes static files from one GitHub repository. After a one-time enrollment, every new folder gets its own HTTPS hostname. Site visitors can see all published files.

## Approve the owner once

1. Give VR your GitHub profile URL for one-time owner approval after signup. Create your own account at https://github.com/signup or sign in. Verify your email and enable two-factor authentication. Keep recovery codes private. Give your coding assistant access to just the repository you create.
2. Create an **empty public repository** at https://github.com/new named preview-homes. Skip the README, license and .gitignore. This workflow expects a main branch. For private code, keep the source elsewhere and publish only safe static output in this repository.
3. Unzip the starter. In the directory containing check.py, confirm that .github/workflows/publish.yml exists. A browser drag and drop can miss the hidden .github folder. With Git, Python 3 and GitHub CLI installed, run the commands below. Replace YOUR-USERNAME first.

```sh
gh auth login --web --git-protocol https
gh auth setup-git
python3 check.py
git init -b main
git add .github/workflows/publish.yml check.py public README.md
git commit -m "Publish sample real estate previews"
git remote add origin https://github.com/YOUR-USERNAME/preview-homes.git
git push -u origin main
gh api repos/YOUR-USERNAME/preview-homes --jq '{repo: .id, owner: .owner.id, url: .html_url}'
```

4. In GitHub Actions, check **Publish static real estate previews**. It checks the site folders, then writes only public files to the generated platinum-static branch using GitHub's built-in token. Allow Actions and a workflow with contents write permission for this repository. If GitHub refuses to push the workflow file, authorize the workflow scope with `gh auth refresh -h github.com -s workflow` and push again. No Platinum password, SSH key, runner or Cloudflare token goes here.
5. Use a new public, non-fork repository beginning with preview- for each project collection. The importer checks approved accounts every 15 minutes. GitHub can delay schedules. You never need to register an individual repo.
6. Read the numeric repo ID from step 3. For ID 12345, the examples appear at https://r12345--listing.t.vrcp.net/ and https://r12345--open-house.t.vrcp.net/. These are illustrative addresses. Replace 12345 with your actual ID. A green publishing workflow means the generated branch is ready for import.

## Add a site

Create public/lake-house/index.html. Use relative URLs like ./images/photo.webp. Add files, commit and push to main. Your URL follows https://rREPOID--lake-house.t.vrcp.net/. No additional DNS or Plesk configuration is required. For another repository, reuse the starter and its own repo ID.

Use lowercase slug words separated by single hyphens, up to 47 characters. Each folder needs index.html. Keep all projects together, up to 100 MiB and 5,000 entries per published tree. Use simple filenames without spaces. The checker lists permitted static file types. Compile frameworks before committing. No server runtime, real forms, tracking secrets, personal data or sensitive cookies. All subdomains share a parent domain. Never trust sibling sites or set parent-domain cookies.

## Verify or roll back

Run `git ls-remote origin refs/heads/platinum-static` and compare its commit to /revision.txt on the site. Open the site on desktop and phone. Check navigation and images. Revert a change on main to restore a previous version. Deleting a site folder removes that site after the next successful import. Deleting the repo or making it private can leave the last published version live. Ask VR to remove the hosted files when retiring a repository.

## Prompt for Codex or Claude Code

Use my connected preview-homes repository. Read README.md and check.py. Create public/lake-house/index.html and relative assets for a fictional waterfront listing. Keep existing sites. Use no real contact data or live forms. Run python3 check.py, test in browser at phone and desktop sizes, and publish to main if authorized. Otherwise open a pull request. Verify the publishing run, then compare the platinum-static commit against https://rREPOID--lake-house.t.vrcp.net/revision.txt using the numeric GitHub repository ID you resolve. Report the verified site or identify the pending step.
