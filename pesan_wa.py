from twilio.rest import Client

def send_alert(pesan):
    # Kredensial akun Twilio kamu
    account_sid = '"'
    auth_token = '"'
    client = Client(account_sid, auth_token)

    # Kirim pesan WhatsApp
    message = client.messages.create(
        from_='whatsapp:+14155238886', 
        to='whatsapp:',   
        body=pesan
    )

    print("✅ Pesan WhatsApp terkirim:", message.sid)
