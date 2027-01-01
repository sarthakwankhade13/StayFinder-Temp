# StayFinder on Vercel

This is a server-side Flet application. Uploading the Python source as a static
website does not start it. `app.py` exports the ASGI application, while
`requirements.txt` installs the web runtime matching the existing Flet code.
The Windows launcher remains available for local use.

## Project settings

- Connect the GitHub repository `sarthakwankhade13/StayFinder-Temp`.
- Use production branch `main` and the repository root as Root Directory.
- Select the FastAPI framework preset (also specified in `vercel.json`).
- Clear any custom Build Command or Output Directory left from a static site.
- Enable Fluid compute for WebSocket support. Flet requires a WebSocket
  connection between the browser and Python application.
- Registration email codes use Supabase Auth. Enable the Email provider and
  new user signups. Include `{{ .Token }}` in the Magic Link and Confirm
  signup email templates. Configure a mail provider in Supabase Auth for
  delivery to people outside the project team.
- For other application emails (including booking notifications), set
  `SENDER_EMAIL` and `APP_PASSWORD` for the Gmail account you control.
- Add `SUPABASE_URL`, `SUPABASE_KEY`, and a stable random
  `FLET_SECRET_KEY` as server-side environment variables for Production and
  any Preview deployments that need these services. Use the values from your
  local settings; do not commit or upload `secrets.local.json`.
- Deploy the updated repository and inspect the Build and Runtime logs.

## Verification

Open the deployment's actual `.vercel.app` domain from the dashboard. The
`vercel.com/engineer-315f/stayfinder` URL is the project management page.
Confirm the home screen renders, the `/ws` connection upgrades successfully,
and database-backed listing and sign-in operations work.

For a local smoke test with Python 3.12:

```powershell
py -3.12 -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe -m uvicorn app:app --port 8550
```

Then visit `http://localhost:8550`.

## Operational limits

Vercel closes WebSockets when a function reaches its maximum duration. Flet
sessions reside in an individual Python process; reconnecting to a different
instance can lose the active UI session. Verify reconnection behavior before
relying on this deployment for bookings.

On Vercel, relative file writes use temporary storage. Existing photo paths and
Excel exports are not durable across instances or deployments. Move persistent
photos to object storage (such as Supabase Storage) before relying on photo
uploads in production. On Vercel, registration uses the browser file picker
and uploads through the app's HTTPS endpoint.

Documentation:
- https://vercel.com/docs/functions/runtimes/python
- https://vercel.com/docs/functions/websockets
- https://flet.dev/docs/publish/web/dynamic-website/
