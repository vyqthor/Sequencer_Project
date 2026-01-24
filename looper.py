import time
from playback import Playback

class Looper:
    def __init__(self, sound_library):
        self.playback = Playback(sound_library)
    
    def play_pattern(self, pattern, bpm=120, num_loops=1):
        """Play a pattern with timing"""
        # Calculate 16th note duration (4 steps per beat)
        step_duration = 60 / bpm / 4
        
        for loop in range(num_loops):
            print(f"\nLoop {loop + 1}/{num_loops}")
            
            for step in range(1, 17):  # Steps 1-16
                # Get which instruments play on this step
                active_sounds = []
                for instrument, steps in pattern.tracks.items():
                    if steps[step - 1] == 1:
                        active_sounds.append(instrument)
                
                # Play them
                if active_sounds:
                    print(f"Step {step}: {active_sounds}")
                    self.playback.play_sounds(active_sounds)
                
                # Wait for next step
                time.sleep(step_duration)
        
        # Wait for final sounds to finish
        time.sleep(0.5)
# Test it
if __name__ == "__main__":
    from sounds import SoundLibrary
    from pattern import Pattern
    
    # Load sounds
    library = SoundLibrary()
    print(f"Loaded {len(library.sounds)} sounds\n")
    
    # Create a pattern
    pattern = Pattern("Test Loop", tempo=120, sound_library=library)
    pattern.set_steps("kick", [1, 5, 9, 13])
    pattern.set_steps("snare", [5, 13])
    pattern.set_steps("hat-close", [3, 7, 11, 15])
    
    print(f"Pattern to play: {pattern}\n")
    
    # Create looper and play pattern
    looper = Looper(library)
    looper.play_pattern(pattern, bpm=120, num_loops=2)