-- Website quote form: database-side protection for public.web_enquiries (2026-12-16)
-- Safe to run more than once.

-- 1. Public visitors may only INSERT (RLS already allows insert-only); drop the extra table rights they never need.
revoke truncate, references, trigger on public.web_enquiries from anon, authenticated;

-- 2. Hard length limits, so nobody can store huge payloads.
alter table public.web_enquiries drop constraint if exists web_enquiries_len;
alter table public.web_enquiries add constraint web_enquiries_len check (
  char_length(coalesce(name,''))     <= 120 and char_length(coalesce(company,''))  <= 160 and
  char_length(coalesce(country,''))  <= 80  and char_length(coalesce(email,''))    <= 160 and
  char_length(coalesce(phone,''))    <= 40  and char_length(coalesce(product,''))  <= 160 and
  char_length(coalesce(quantity,'')) <= 80  and char_length(coalesce(incoterm,'')) <= 10  and
  char_length(coalesce(port,''))     <= 120 and char_length(coalesce(message,''))  <= 4000 and
  char_length(coalesce(page,''))     <= 200
) not valid;

-- 3. Required fields and rate limits on every insert (also covers anyone posting to the REST API directly).
create or replace function public.web_enquiry_guard() returns trigger
language plpgsql security definer set search_path = public as $$
begin
  if char_length(trim(coalesce(new.name,''))) < 2 or char_length(trim(coalesce(new.product,''))) < 2
     or char_length(trim(coalesce(new.country,''))) < 2 then
    raise exception 'invalid enquiry' using errcode = '22023';
  end if;
  if coalesce(trim(new.email),'') = '' and coalesce(trim(new.phone),'') = '' then
    raise exception 'email or phone required' using errcode = '22023';
  end if;
  if new.email is not null and new.email !~* '^[^\s@]+@[^\s@]+\.[a-z]{2,}$' then
    raise exception 'invalid email' using errcode = '22023';
  end if;
  -- max 5 enquiries an hour from the same email or phone
  if (select count(*) from public.web_enquiries w
        where w.created_at > now() - interval '1 hour'
          and ((new.email is not null and w.email = new.email) or (new.phone is not null and w.phone = new.phone))) >= 5 then
    raise exception 'too many requests' using errcode = '54000';
  end if;
  -- max 60 enquiries in 10 minutes overall (flood protection)
  if (select count(*) from public.web_enquiries w where w.created_at > now() - interval '10 minutes') >= 60 then
    raise exception 'too many requests' using errcode = '54000';
  end if;
  return new;
end $$;
revoke all on function public.web_enquiry_guard() from public, anon, authenticated;

drop trigger if exists web_enquiry_guard on public.web_enquiries;
create trigger web_enquiry_guard before insert on public.web_enquiries
  for each row execute function public.web_enquiry_guard();

create index if not exists web_enquiries_created_at_idx on public.web_enquiries (created_at desc);
