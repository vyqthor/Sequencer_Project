import pygame

class Playback:
    def __init__(self, sound_library):
        pygame.mixer.init(frequency=44100, size=-16, channels=2, buffer=512)
        pygame.mixer.set_num_channels(64)
        self.sound_library = sound_library
        self.loaded_sounds = {}
        self.mode = "fadeout"  # ← Add mode: "fadeout" or "stop"
        self._load_all_sounds()

    def _load_all_sounds(self):
        """Load all sound files into memory"""
        for sound in self.sound_library.get_all_sounds():
            pygame_sound = pygame.mixer.Sound(sound.file_path)
            self.loaded_sounds[sound.name] = pygame_sound

        
    def set_mode(self, mode):
        """Set playback mode: 'fadeout' or 'stop'"""
        if mode in ["fadeout", "stop"]:
            self.mode = mode
    
    def play_sounds(self, sound_names, step_duration_ms=None):
        """Play sounds according to current mode"""
        if self.mode == "stop":
            # Hard stop mode
            pygame.mixer.stop()
            pygame.time.wait(5)
        
        # Play sounds
        for name in sound_names:
            if name in self.loaded_sounds:
                sound = self.loaded_sounds[name]
                channel = sound.play()
                
                # Apply fadeout if in fadeout mode
                if self.mode == "fadeout" and step_duration_ms and channel:
                    fadeout_time = min(50, step_duration_ms // 4)
                    channel.fadeout(int(fadeout_time))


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