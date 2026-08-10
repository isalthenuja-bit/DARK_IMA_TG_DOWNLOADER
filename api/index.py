import os,tempfile
from pathlib import Path
from urllib.parse import urlparse
from fastapi import FastAPI,HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel
from telethon import TelegramClient
from telethon.sessions import StringSession

app=FastAPI(title="DARK IMA TG DOWNLOADER")
API_ID=int(os.environ["TG_API_ID"]); API_HASH=os.environ["TG_API_HASH"]; SESSION=os.environ["TG_SESSION_STRING"]

class Req(BaseModel): url:str

def parse_url(url):
    p=urlparse(url.strip())
    if p.netloc.lower() not in {"t.me","www.t.me","telegram.me","www.telegram.me"}: raise ValueError("Only Telegram links are supported.")
    x=[v for v in p.path.split("/") if v]
    try:
        if len(x)>=2 and x[0]!="c": return x[0],int(x[1])
        if len(x)>=3 and x[0]=="c": return int("-100"+x[1]),int(x[2])
    except: pass
    raise ValueError("Unsupported Telegram message URL.")

@app.get("/api/health")
async def health(): return {"ok":True,"service":"DARK IMA TG DOWNLOADER"}

@app.post("/api/download")
async def download(req:Req):
    try: entity,msg_id=parse_url(req.url)
    except ValueError as e: raise HTTPException(400,str(e))
    client=TelegramClient(StringSession(SESSION),API_ID,API_HASH)
    try:
        await client.connect()
        if not await client.is_user_authorized(): raise HTTPException(500,"Telegram session is not authorized.")
        msg=await client.get_messages(entity,ids=msg_id)
        if not msg or not msg.media: raise HTTPException(404,"No downloadable media found.")
        d=tempfile.mkdtemp(prefix="dark_ima_")
        path=await client.download_media(msg,file=d)
        if not path: raise HTTPException(404,"Telegram returned no media file.")
        await client.disconnect()
        return FileResponse(path,filename=Path(path).name,media_type="application/octet-stream")
    except HTTPException:
        await client.disconnect(); raise
    except Exception as e:
        await client.disconnect(); raise HTTPException(502,f"Telegram error: {e}")
