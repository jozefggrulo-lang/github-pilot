import sys
from onvif import ONVIFCamera

CAMERA_IP = "192.168.1.108"
CAMERA_PORT = 80  # Skús 80, prípadne 8080 alebo 8999 ak port 80 nefunguje
USERNAME = "admin"
PASSWORD = "heslo"  # Doplň reálne heslo

print(f"[+] Pripájam sa na ONVIF službu kamery {CAMERA_IP}:{CAMERA_PORT}...")
try:
    mycam = ONVIFCamera(CAMERA_IP, CAMERA_PORT, USERNAME, PASSWORD)
    print("[ok] Pripojenie k ONVIF úspešné!")

    device_info = mycam.devicemgmt.GetDeviceInformation()
    print(f"[ok] Výrobca: {device_info.Manufacturer}, Model: {device_info.Model}")

    media_service = mycam.create_media_service()
    profiles = media_service.GetProfiles()
    print(f"[+] Nájdené video profily: {len(profiles)}")

    for profile in profiles:
        stream_setup = {
            'Stream': 'RTP-Unicast',
            'Transport': {'Protocol': 'RTSP'}
        }
        req = media_service.create_type('GetStreamUri')
        req.ProfileToken = profile.token
        req.StreamSetup = stream_setup
        
        uri_resp = media_service.GetStreamUri(req)
        print(f"  -> Profil [{profile.Name}] RTSP URL: {uri_resp.Uri}")

except Exception as e:
    print(f"[!] CHYBA pri ONVIF komunikácii: {e}")
