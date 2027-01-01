# StayFinder on Vercel

## Set up a new Supabase database

1. In the new project's SQL Editor, run `supabase/migrations/001_stayfinder.sql`
   once. It creates five empty tables in one transaction. It does not copy
   existing data or change Supabase's managed Auth schema. If you already ran
   it, skip it. Run `supabase/migrations/002_private_photos.sql` to create the
   private `stayfinder-photos` bucket for profile and room images.
2. Set `SUPABASE_URL` to `https://ftodcxbhphggjltcgzlb.supabase.co` and `SUPABASE_KEY` to its
   publishable (or legacy anon) key for email OTP. Set `SUPABASE_SERVER_KEY`
   to the same project's server secret (or legacy service_role key) in the
   Vercel server environment. The Python server uses it for the private tables.
   Keep this key out of browser code, Git, and chat.
3. If using the admin portal, set `STAYFINDER_ADMIN_PASSWORD` to a new private
   password for the admin login. Configure the new project's email settings
   described below, deploy the updated code, and complete a test registration.
   Check Authentication → Users for the verified identity and Table Editor →
   users or owners for the completed profile. Check the saved photo_path and
   matching Storage object, then open the photo in a new session.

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

New photos use private Storage. The server accepts JPEG, PNG, and WebP up to
3 MiB and retrieves saved objects with server credentials. Legacy local photos
can still display when the original files exist. If moving rows between projects,
copy the referenced Storage objects to the same keys in the destination bucket.
Temporary browser uploads and Excel reports use the app filesystem.

Documentation:
- https://vercel.com/docs/functions/runtimes/python
- https://vercel.com/docs/functions/websockets
- https://flet.dev/docs/publish/web/dynamic-website/
