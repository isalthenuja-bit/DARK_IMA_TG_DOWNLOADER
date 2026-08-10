# DARK IMA TG DOWNLOADER — Vercel

Deploy the whole folder as one Vercel project.

IMPORTANT: Vercel Functions are ephemeral/stateless, so do not upload the Telethon `.session` file. Convert it to a Telethon StringSession and store that string as a Vercel Environment Variable.

## Convert existing session on Termux

Create `convert.py`:
```python
from telethon.sync import TelegramClient
from telethon.sessions import StringSession
api_id=123456
api_hash="YOUR_API_HASH"
with TelegramClient("dark_ima_session",api_id,api_hash) as c:
    print(StringSession.save(c.session))
```
Run `python convert.py` and copy the printed string.

## Vercel Environment Variables

Add:
- TG_API_ID
- TG_API_HASH
- TG_SESSION_STRING

Never publish the StringSession, API hash, or `.session` file.

The API is `/api/download`; the health check is `/api/health`.
