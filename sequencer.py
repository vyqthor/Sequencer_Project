from pattern import Pattern
from sounds import SoundLibrary
import copy

class Sequencer:
    def __init__(self):
        self.sound_library = SoundLibrary()  # Load sounds once
        self.current_pattern = Pattern(sound_library=self.sound_library)  # Start with blank
        self.saved_patterns = {}  # Will store Pattern objects by number
    
    def save_pattern(self, pattern_number, name=None):
        """Save current pattern to saved_patterns"""
        pattern_copy = self.current_pattern.copy()
        if name:
            pattern_copy.name = name
        self.saved_patterns[pattern_number] = pattern_copy

    def load_pattern(self, pattern_number):
        """Load a saved pattern into current_pattern"""
        if pattern_number in self.saved_patterns:
            self.current_pattern = self.saved_patterns[pattern_number].copy()
        else:
            raise ValueError(f"No saved pattern with number {pattern_number}")
    
    def new_pattern(self):
        """Replace current_pattern with a fresh blank one"""
        self.current_pattern = Pattern(sound_library=self.sound_library)

    def list_saved_patterns(self):
        """Return a list of saved pattern numbers and their names"""
        return [(num, pat.name) for num, pat in self.saved_patterns.items()]
    
    def __str__(self):
        return f"Sequencer(current_pattern={self.current_pattern}, saved_patterns={len(self.saved_patterns)})"
    
# Test it
if __name__ == "__main__":
    # Create sequencer
    seq = Sequencer()
    print(f"Created sequencer with {len(seq.sound_library.sounds)} sounds loaded\n")
    
    # Edit current pattern
    seq.current_pattern.name = "My Beat"
    seq.current_pattern.set_steps("kick", [1, 5, 9, 13])
    seq.current_pattern.set_steps("snare", [5, 13])
    print(f"Current pattern: {seq.current_pattern}")
    print(f"Kick steps: {seq.current_pattern.get_steps('kick')}\n")
    
    # Save it
    seq.save_pattern(1, "Saved Beat v1")
    print(f"Saved as pattern 1")
    print(f"Saved patterns: {seq.list_saved_patterns()}\n")
    
    # Modify current pattern
    seq.current_pattern.set_steps("kick", [1, 2, 3, 4])  # Change kick pattern
    print(f"Modified current pattern kick: {seq.current_pattern.get_steps('kick')}")
    print(f"Saved pattern 1 kick still: {seq.saved_patterns[1].get_steps('kick')}\n")
    
    # Load it back
    seq.load_pattern(1)
    print(f"Loaded pattern 1 back to current")
    print(f"Current pattern kick: {seq.current_pattern.get_steps('kick')}")