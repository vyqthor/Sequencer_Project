import copy
from sounds import *

class Pattern:
    def __init__(self, name="Untitled", tempo=120, time_signature=(4, 4), sound_library=None):
        self.name = name
        self.tempo = tempo
        self.time_signature = time_signature
        self.sound_library = sound_library  # Store reference to shared library
        self.tracks = {}
        self._initialize_tracks()
    
    def _initialize_tracks(self):
        """Create empty 16-step grid for all instruments"""
        if self.sound_library is None:
            raise ValueError("Pattern requires a SoundLibrary to initialize tracks")
        
        for sound in self.sound_library.get_all_sounds():
            self.tracks[sound.name] = [0] * 16
    
    def copy(self):
        "Return a deep copy of this pattern"
        new_pattern = Pattern(
            name= self.name, 
            tempo= self.tempo, 
            time_signature= self.time_signature,
            sound_library= self.sound_library
            )
        new_pattern.tracks = copy.deepcopy(self.tracks)
        return new_pattern
    
    def set_step(self, instrument, step, value):
        "Set a specific step for the given instrument"
        if instrument not in self.tracks:
            raise ValueError(f"Instrument '{instrument}' not found in pattern.")
        index = step - 1
        if 0 <= index < 16:
            self.tracks[instrument][index] = value
        else:
            raise IndexError("Step must be between 1 and 16.")
    
    def set_steps(self, instrument, steps):
        "Set specified steps to 1 for the given instrument"
        if instrument not in self.tracks:
            raise ValueError(f"Instrument '{instrument}' not found in pattern.")
        for step in steps:
            index = step - 1
            if 0 <= index < 16:
                self.tracks[instrument][index] = 1
            else:
                raise IndexError("Step must be between 1 and 16.")
    
    def get_steps(self, instrument):
        "Get the step list for the given instrument"
        if instrument not in self.tracks:
            raise ValueError(f"Instrument '{instrument}' not found in pattern.")
        return self.tracks[instrument]
    
    def clear(self):
        self._initialize_tracks()
    pass
    
    def __str__(self):
        return f"Pattern(name={self.name}, tempo={self.tempo}, time_signature={self.time_signature})"
    
if __name__ == "__main__":
    from sounds import SoundLibrary
    
    library = SoundLibrary()
    print(f"Loaded {len(library.sounds)} sounds\n")
    
    pattern = Pattern("Test Pattern", tempo=120, sound_library=library)
    print(pattern)
    print(f"\nPattern has {len(pattern.tracks)} tracks")
    print(f"Track names: {list(pattern.tracks.keys())[:5]}...")  # Show first 5