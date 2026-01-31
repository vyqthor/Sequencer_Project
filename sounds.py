import os

def sort_sounds_musically(sounds):
    """Sort sounds in musical order (pitch-based for notes, alphabetical for others)"""
    
    # Define note order
    note_order = ['c', 'd', 'e', 'f', 'g', 'a', 'b']
    
    def get_sort_key(sound):
        name = sound.name.lower()
        
        # Check if it's a musical note (has octave number)
        # Possible formats: "c1", "c1#", "c#1"
        
        # First, check if there's a digit (octave)
        octave = None
        for char in name:
            if char.isdigit():
                octave = int(char)
                break
        
        if octave is None:
            # Not a note - sort alphabetically after notes
            return (1, name)
        
        # Extract note letter (first character)
        note = name[0]
        
        # Check for sharp symbol anywhere in the name
        is_sharp = '#' in name
        
        # Create sort key: (octave, note_position, is_sharp)
        try:
            note_pos = note_order.index(note)
            # Sharp notes come after their natural note
            sharp_offset = 0.5 if is_sharp else 0
            return (0, octave, note_pos + sharp_offset)
        except ValueError:
            # Note letter not in note_order, sort alphabetically
            return (1, name)
    
    return sorted(sounds, key=get_sort_key)


class Sound:
    def __init__(self, name, file_path, category):
        self.name = name
        self.file_path = file_path
        self.category = category
    
    def __repr__(self):
        return f"Sound('{self.name}', category='{self.category}')"


class SoundLibrary:
    def __init__(self, samples_directory="samples"):
        self.sounds = []
        self.load_from_directory(samples_directory)
        self.sounds = sort_sounds_musically(self.sounds)
    
    def load_from_directory(self, directory):
        """Scan directory and create Sound objects"""
        for category in os.listdir(directory):
            category_path = os.path.join(directory, category)
            if os.path.isdir(category_path):
                for filename in os.listdir(category_path):
                    if filename.endswith('.wav'):
                        name, _ = os.path.splitext(filename)
                        file_path = os.path.join(category_path, filename)
                        sound = Sound(name, file_path, category)
                        self.sounds.append(sound)

    def get_all_sounds(self):
        return self.sounds
    
    def get_sounds_by_category(self, category):
        return [s for s in self.sounds if s.category == category]
    
    def get_sound_names(self):
        return [s.name for s in self.sounds]


# Test it
if __name__ == "__main__":
    library = SoundLibrary()
    print(f"Total sounds loaded: {len(library.sounds)}")
    print(f"\nDrumkit sounds: {len(library.get_sounds_by_category('Drumkit'))}")
    print(f"Bass sounds: {len(library.get_sounds_by_category('Bass'))}")
    print(f"\nAll sound names:")
    for name in library.get_sound_names():
        print(f"  - {name}")