from sounds import get_instruments

patterns = {}        
pattern_names = {}   # user-given names

def create_pattern(pattern_number, pattern_name = ''):
    pattern = {}
    for i in get_instruments():
        pattern[i] = [0] * 16
    patterns[pattern_number] = pattern
    pattern_names[pattern_number] = pattern_name

def set_steps(pattern_number, instrument, steps):
    pattern = patterns[pattern_number]
    instrument_steps = pattern[instrument]
    for step in steps:
        index = step - 1
        instrument_steps[index] = 1


def get_pattern(pattern_number):
    pass

def get_pattern_name():
    pass

if __name__ == "__main__":
    create_pattern(1, "Test Beat")
    set_steps(1, "Kick", [1, 5, 9, 13])
    print(patterns[1]["Kick"])  # Should show 1s at positions 0, 4, 8, 12