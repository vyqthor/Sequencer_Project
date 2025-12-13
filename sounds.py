import os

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