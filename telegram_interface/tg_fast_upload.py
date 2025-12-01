from FastTelethonhelper import fast_upload

async def send_files(client,user,hidden_user,files,msg = ""):
    media = []
    for file_path in files:
        print(f"Upload: {file_path}")
        file_obj = await fast_upload(
            client,
            file_location=file_path,
            reply=None,
            name=None
        )
        m = await client.send_message(hidden_user, file=file_obj)
        media.append(m.media.document)

    # Отправляем итоговое сообщение
    await client.send_message(user, msg, file = media)