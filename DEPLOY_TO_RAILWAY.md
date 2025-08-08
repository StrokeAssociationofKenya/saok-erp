# Deploying to Railway (one-click)

This repository is prepared for Dockerless deployment to Railway. It contains a `railway.json` template and a `Procfile`.

## Option A — One-click (after pushing to GitHub)
1. Push this repo to GitHub (see `create_and_push.sh` helper).
2. Click the Railway "Deploy from Template" link (replace USERNAME/REPO with your GitHub repo):


```html
<a href="https://railway.app/new/template?templateUrl=https://github.com/USERNAME/REPO" target="_blank">
  <img src="https://railway.app/button.svg" alt="Deploy to Railway">
</a>
```

3. Railway will detect the services and settings; add environment variables in the Railway dashboard (`DATABASE_URL`, `SECRET_KEY`, `ACCESS_TOKEN_EXPIRE_MINUTES`, `ALLOW_ORIGINS`).

## Option B — Using GitHub CLI script (quick)
1. Install `gh` (GitHub CLI) and authenticate: `gh auth login`.
2. Run `./create_and_push.sh your-repo-name public` from the repo root. This will create the GitHub repo and push.
3. Click the Deploy link shown by the script or use the HTML button above.

## Environment variables required
- DATABASE_URL — e.g. provided by Railway Postgres plugin
- SECRET_KEY — a long random secret for JWT signing
- ACCESS_TOKEN_EXPIRE_MINUTES — e.g. 60
- ALLOW_ORIGINS — comma-separated list of allowed origins (e.g. https://yourdomain.com)

## Notes
- The frontend is built and served as static files. The backend will attempt to serve `backend/../frontend/dist/` if present after build.
- Railway may require you to add a plugin (Postgres). After adding the plugin, copy the DATABASE_URL value into the Railway environment variables.
