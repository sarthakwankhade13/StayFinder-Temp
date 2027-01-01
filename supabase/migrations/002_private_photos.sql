-- Run in the new project's SQL Editor after the StayFinder tables exist.
insert into storage.buckets (id, name, public, file_size_limit, allowed_mime_types)
values ('stayfinder-photos', 'stayfinder-photos', false, 3145728,
        array['image/jpeg', 'image/png', 'image/webp'])
on conflict (id) do update set public = false,
    file_size_limit = excluded.file_size_limit,
    allowed_mime_types = excluded.allowed_mime_types;
-- The trusted Python server accesses this bucket with SUPABASE_SERVER_KEY.
-- No browser or anonymous Storage policies are required.
