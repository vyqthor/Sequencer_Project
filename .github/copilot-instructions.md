# Sequencer Project - AI Agent Instructions

## Architecture Overview

This is a **drum/music pattern sequencer** - a 16-step grid where users define which instruments play at which beats. The architecture separates concerns into five key modules:

- **`sounds.py`**: Instrument definitions (Drums, Guitar, Bass, Synth). Call `get_instruments()` to get all available sounds.
- **`sequencer.py`**: Core pattern logic. Stores patterns in `patterns` dict (pattern_number → {instrument → [16 steps]}). Steps are 1-indexed when passed to `set_steps()` but 0-indexed in internal storage.
- **`playback.py`**: (stub) Will handle audio output/timing
- **`looper.py`**: (stub) Will handle pattern looping/sequencing
- **`display.py`**: (stub) Will handle UI rendering
- **`main.py`**: (stub) Entry point

## Data Model

Patterns use a **16-step binary array** per instrument:
```python
pattern = {
    "Kick": [1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0],  # plays on beats 1,5,9,13
    "Snare": [0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0]  # plays on beats 3,7,11,15
}
```

The `set_steps()` function converts user-friendly 1-indexed beat numbers to 0-indexed array positions: `set_steps(1, "Kick", [1, 5, 9, 13])` sets indices 0, 4, 8, 12.

## Critical Patterns

**1. Instrument Access**: Always use `get_instruments()` from `sounds.py` when iterating instruments. Don't hardcode instrument lists—they're defined centrally in `sounds.py`.

**2. Pattern Initialization**: Call `create_pattern(number, name)` to initialize a new pattern. This creates empty 16-step arrays for all instruments automatically.

**3. Step Indexing**: API uses 1-indexed beats (user-friendly), but internal arrays are 0-indexed. The `- 1` conversion in `set_steps()` is intentional.

## Module Responsibilities

- **Expansion order** when implementing features: `sequencer.py` (pattern core) → `sounds.py` (instruments) → `playback.py` (audio) → `looper.py` (sequencing) → `display.py` (UI) → `main.py` (integration)
- **No cross-dependencies**: Only `sequencer.py` imports `sounds.py`. Other modules should import only what they need.
- **Testing**: Run `python <module>.py` directly to test with the included `if __name__ == "__main__"` blocks.

## Active Development Areas

- `pattern.py` is currently empty—this may be for pattern persistence or advanced pattern operations
- `playback.py`, `looper.py`, `display.py` are all stubs needing implementation
- Consider what `pattern.py` should contain before implementing other modules (might own pattern serialization/validation)

## Development Tips

1. Test incrementally with `if __name__ == "__main__"` blocks in each module
2. Keep `patterns` dict operations in `sequencer.py` only—don't replicate this logic elsewhere
3. Instruments are categorized (DRUMS, GUITAR, BASS, SYNTH) in `sounds.py` for future use (filtering, grouping)
4. The 16-step grid is a hard constraint—verify step ranges stay within [1, 16] in user-facing APIs
