# main.py - Demo script
from sounds import SoundLibrary
from sequencer import Sequencer
from looper import Looper

# Initialize
library = SoundLibrary()
seq = Sequencer()
looper = Looper(library)

# Create a beat
seq.current_pattern.name = "My First Beat"
seq.current_pattern.set_steps("kick", [1, 5, 9, 13])
seq.current_pattern.set_steps("snare", [5, 13])
seq.current_pattern.set_steps("hat-close", [1, 3, 5, 7, 9, 11, 13, 15])

# Play it
print(f"Playing: {seq.current_pattern.name}")
looper.play_pattern(seq.current_pattern, bpm=120, num_loops=4)

# Save it
seq.save_pattern(1, "Four on the Floor")
print(f"\nSaved patterns: {seq.list_saved_patterns()}")