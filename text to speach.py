import  win32com.client
def tts(*args):
    for a in args:
        o1 = win32com.client.Dispatch("SAPI.spvoice")
        o1.speak(f"thanks to {a}")

l = ["ammar","anil","aman","sunil","harry","rajesh"]
tts(*l)
win32com.client.Dispatch("SAPI.SPvoice").speak("thanks for using win32 clint")