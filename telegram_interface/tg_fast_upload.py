from FastTelethonhelper import fast_upload
from telethon.tl.types import DocumentAttributeVideo

async def send_files(client,user,hidden_user,files,msg = ""):
    media = []
    for file in files:
        file_path = file[0]
        print(f"Upload: {file_path}")
        file_obj = await fast_upload(
            client,
            file_location=file_path,
            reply=None,
            name=None,
        )
        
        thumb = None
        if file[2]:
            thumb = await client.upload_file(file[1])
            
        video_attr = DocumentAttributeVideo(
            duration=0,   
            w=0,               
            h=0,               
            supports_streaming=True
        )

        m = await client.send_message(
            hidden_user,
            file=file_obj,
            attributes=[video_attr],
            thumb = thumb
        )
        
        media.append(m.media.document)


    await client.send_message(user, msg, file = media)