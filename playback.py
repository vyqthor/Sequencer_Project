import pygame

class Playback:
    def __init__(self, sound_library):
        pygame.mixer.init()
        pygame.mixer.set_num_channels(32)  # Increase from default 8
        self.sound_library = sound_library
        self.loaded_sounds = {}
        self._load_all_sounds()
    
    # ... rest stays the same
    
    def _load_all_sounds(self):
        """Load all sound files into memory"""
        for sound in self.sound_library.get_all_sounds():
            # Load the .wav file with pygame
            self.loaded_sounds[sound.name] = pygame.mixer.Sound(sound.file_path)
    
    def play_sound(self, sound_name):
        """Play a single sound by name"""
        if sound_name in self.loaded_sounds:
            self.loaded_sounds[sound_name].play()
        else:
            print(f"Sound '{sound_name}' not found")
    
    def play_sounds(self, sound_names):
        """Play multiple sounds simultaneously"""
        for name in sound_names:
            if name in self.loaded_sounds:
                self.loaded_sounds[name].play()


# Test it
if __name__ == "__main__":
    from sounds import SoundLibrary
    import time
    
    library = SoundLibrary()
    playback = Playback(library)
    
    print(f"Loaded {len(playback.loaded_sounds)} sounds")
    print("\nTesting single sound...")
    playback.play_sound("kick")
    time.sleep(1)  # Wait for sound to finish
    
    print("\nTesting multiple sounds...")
    playback.play_sounds(["kick", "snare", "hat-close"])
    time.sleep(2)  # Wait for sounds to finish
    
    print("\nDone!")