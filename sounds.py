# Available instruements
DRUMS = {
    "Kick": {}, 
    "Snare": {}, 
    "HiHat": {}, 
    "Ride": {}, 
    "Crash": {}
    }

GUITAR = {
    "Guitar-C": {}, 
    "Guitar-F": {}, 
    "Guitar-G": {}
    }

BASS = {"Bass-C": {}, 
    "Bass-F": {}, 
    "Bass-G": {}
    }

SYNTH = {"Synth-C": {}, 
    "Synth-F": {}, 
    "Synth-G": {}
    }

def get_instruments():
    return list(DRUMS.keys()) + list(GUITAR.keys()) + list(BASS.keys()) + list(SYNTH.keys())

if __name__ == "__main__":
    print(get_instruments())