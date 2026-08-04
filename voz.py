import pyttsx3

def vocaloid(text):
    global engine
    engine = pyttsx3.init()

    # RATE
    rate = engine.getProperty('rate')   
    print (rate)                        
    engine.setProperty('rate', 125)

    # VOLUME
    volume = engine.getProperty('volume')   
    print (volume)                          
    engine.setProperty('volume',1.0)

    # VOICE
    voices = engine.getProperty('voices')       
    #engine.setProperty('voice', voices[0].id)
    #for i, voice in enumerate(voices):
        #print(f"Voice {i}: {voice.name} - {voice.id}")  
    engine.setProperty('voice', voices[0].id)

    engine.say(text)
    engine.runAndWait()