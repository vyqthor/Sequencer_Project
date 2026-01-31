import tkinter as tk
from tkinter import ttk
from sounds import SoundLibrary
from sequencer import Sequencer
from looper import Looper
import threading
import time

class SequencerGUI:
    def __init__(self):
        # Initialize backend
        self.library = SoundLibrary()
        self.sequencer = Sequencer()
        self.looper = Looper(self.library)
        self.is_playing = False
    
         # Organize instruments for display (musically sorted)
        all_instruments = self._organize_instruments_for_display()
        self.selected_instruments = all_instruments  # ← Use organized list
    
        # Create window
        self.window = tk.Tk()
        self.window.title("Step Sequencer")
        self.window.geometry("1120x1120")  # ← Bigger window for all instruments
        
        # Store button references for visual feedback
        self.step_buttons = {}
        
        self._create_ui()
    
    def _create_ui(self):
        """Build the user interface"""
        # Top section - Pattern info and controls
        self._create_top_panel()
        # self._create_instrument_selector() # (Optional: implement later)
        # Middle section - The step grid
        self._create_step_grid()
        # Bottom section - Playback controls
        self._create_bottom_panel()
        # Legend
        self._create_legend()
    
    def _create_top_panel(self):
        """Pattern name and tempo controls"""
        top_frame = tk.Frame(self.window, bg="lightgray", height=60)
        top_frame.pack(fill=tk.X, padx=10, pady=10)
        
        # Pattern name
        tk.Label(top_frame, text="Pattern:", font=("Bahnschrift", 12)).pack(side=tk.LEFT, padx=5)
        self.pattern_name_var = tk.StringVar(value="Untitled")
        pattern_entry = tk.Entry(top_frame, textvariable=self.pattern_name_var, font=("Bahnschrift", 12), width=15)
        pattern_entry.pack(side=tk.LEFT, padx=5)
        
        # Save button
        save_btn = tk.Button(
            top_frame, 
            text="💾 Save", 
            font=("Bahnschrift", 10),
            command=self.save_pattern
        )
        save_btn.pack(side=tk.LEFT, padx=5)
        
        # Pattern selector dropdown
        tk.Label(top_frame, text="Load:", font=("Bahnschrift", 12)).pack(side=tk.LEFT, padx=(20, 5))
        self.pattern_selector = ttk.Combobox(top_frame, state="readonly", width=15)
        self.pattern_selector.pack(side=tk.LEFT, padx=5)
        self.pattern_selector.bind("<<ComboboxSelected>>", self.load_selected_pattern)
        self._update_pattern_list()
        
        # Tempo
        tk.Label(top_frame, text="BPM:", font=("Bahnschrift", 12)).pack(side=tk.LEFT, padx=(20, 5))
        self.tempo_var = tk.IntVar(value=120)
        tempo_spinbox = tk.Spinbox(top_frame, from_=60, to=200, textvariable=self.tempo_var, width=5)
        tempo_spinbox.pack(side=tk.LEFT)

    def save_pattern(self):
        """Save current pattern to next available slot"""
        # Get pattern name from entry field
        pattern_name = self.pattern_name_var.get()
        
        # Find next available pattern number
        pattern_num = len(self.sequencer.saved_patterns) + 1
        
        # Save it
        self.sequencer.save_pattern(pattern_num, pattern_name)
        
        # Update dropdown list
        self._update_pattern_list()
        
        # Give feedback
        print(f"Saved as Pattern {pattern_num}: {pattern_name}")
        
        # Update pattern label
        self.pattern_label.config(text=f"Pattern {pattern_num}: {pattern_name}")

    def load_selected_pattern(self, event=None):
        """Load pattern selected from dropdown"""
        selection = self.pattern_selector.get()
        if not selection:
            return
        
        # Parse "Pattern 1: My Beat" -> 1
        pattern_num = int(selection.split(":")[0].replace("Pattern ", ""))
        
        # Load it
        self.sequencer.load_pattern(pattern_num)
        
        # Update UI
        self.pattern_name_var.set(self.sequencer.current_pattern.name)
        self.tempo_var.set(self.sequencer.current_pattern.tempo)
        self._update_grid_display()
        
        print(f"Loaded Pattern {pattern_num}")

    def _update_pattern_list(self):
        """Refresh the pattern selector dropdown"""
        patterns = self.sequencer.list_saved_patterns()
        pattern_names = [f"Pattern {num}: {name}" for num, name in patterns]
        self.pattern_selector['values'] = pattern_names
   
    def _organize_instruments_for_display(self):
        """Organize instruments into display groups"""
        all_sounds = self.library.get_all_sounds()
        
        # Separate into categories
        drums = []
        bass_notes = []
        guitar_chords = []
        synth_pads = []
        
        for sound in all_sounds:
            name_lower = sound.name.lower()
            
            # Check category
            if sound.category.lower() == "drumkit":
                drums.append(sound.name)
            elif sound.category.lower() == "bass":
                bass_notes.append(sound.name)
            elif sound.category.lower() == "guitar":
                guitar_chords.append(sound.name)
            elif sound.category.lower() == "synth":
                synth_pads.append(sound.name)
        
        # Build display list
        display_instruments = []
        
        # Add drums individually
        display_instruments.extend(drums)
        
        # Add bass notes (already sorted musically from SoundLibrary)
        display_instruments.extend(bass_notes)
        
        # Add guitar chords
        display_instruments.extend(guitar_chords)
        
        # Add synth pads
        display_instruments.extend(synth_pads)
        
        return display_instruments

    def _create_instrument_selector(self):
        """Let user choose which instruments to show"""
        selector_frame = tk.Frame(self.window, bg="lightgray")
        selector_frame.pack(fill=tk.X, padx=10, pady=(0, 10))
        
        tk.Label(selector_frame, text="Instruments:", font=("Bahnschrift", 11, "bold"), bg="lightgray").pack(side=tk.LEFT, padx=5)
        
        # Create checkboxes for each instrument category
        all_instruments = list(self.sequencer.current_pattern.tracks.keys())
        
        # Group by category
        drums = [i for i in all_instruments if i in ["kick", "snare", "hat-close", "hi-tom", "low-tom", "mid-tom", "crash"]]
        bass = [i for i in all_instruments if i.startswith(("a", "b", "c", "d", "e", "f", "g")) and len(i) <= 3]
        
        # For now, just show first 12 instruments
        # (You can expand this to checkboxes later if you want)
        info_label = tk.Label(
            selector_frame, 
            text=f"Showing {len(self.selected_instruments)} instruments (Drums + Bass notes)",
            font=("Bahnschrift", 10),
            bg="lightgray"
        )
        info_label.pack(side=tk.LEFT, padx=10)
    
    def _create_legend(self):
        """Create a legend for the step grid"""
        legend_frame = tk.Frame(self.window, bg="lightgray")
        legend_frame.pack(padx=20, pady=(0, 10))
        
        tk.Label(legend_frame, text="Legend:", font=("Bahnschrift", 12, "bold"), bg="lightgray").pack(side=tk.LEFT, padx=5)
        
        tk.Label(legend_frame, text="Active Step", font=("Bahnschrift", 10), bg="#FF5555").pack(side=tk.LEFT, padx=5)
        tk.Label(legend_frame, text="Inactive Step", font=("Bahnschrift", 10), bg="#CCCCCC").pack(side=tk.LEFT, padx=5)
    
    def _create_step_grid(self):
        """Create the main step sequencer grid with beat separators"""
        # Main container with dark background
        grid_container = tk.Frame(self.window, bg="#2C2C2C")
        grid_container.pack(padx=20, pady=10)
        
        # Create 4 beat group frames with visual separation
        beat_frames = []
        for beat in range(4):  # Beats 1-4, 5-8, 9-12, 13-16
            beat_frame = tk.Frame(
                grid_container, 
                bg="darkgray", 
                relief="solid",  # Solid border for clear separation
                borderwidth=3,   # Thick border between groups
                highlightbackground="#555555",
                highlightthickness=2
            )
            beat_frame.pack(side=tk.LEFT, padx=5)  # Space between beat groups
            beat_frames.append(beat_frame)
        
        instruments = self.selected_instruments
        
        # Create headers for each beat group
        for beat_num, beat_frame in enumerate(beat_frames):
            # Header row
            header_row = tk.Frame(beat_frame, bg="darkgray")
            header_row.pack(pady=2)
            
            # Instrument label column (only on first beat)
            if beat_num == 0:
                tk.Label(
                    header_row, 
                    text="Instrument", 
                    width=12, 
                    bg="#333333",
                    fg="white", 
                    font=("Bahnschrift", 9, "bold"),
                    relief="ridge",
                    borderwidth=1
                ).pack(side=tk.LEFT, padx=2)
            
            # Step numbers for this beat (4 steps each)
            for step_in_beat in range(4):
                step = beat_num * 4 + step_in_beat + 1
                is_first_in_group = step_in_beat == 0
                
                # Beat 1, 5, 9, 13 get special styling
                header_bg = "#444444" if is_first_in_group else "#666666"
                font_weight = "bold" if is_first_in_group else "normal"
                
                tk.Label(
                    header_row,
                    text=str(step),
                    font=("Bahnschrift", 10, font_weight),
                    bg=header_bg,
                    fg="white",
                    width=4,
                    relief="raised",
                    borderwidth=2 if is_first_in_group else 1
                ).pack(side=tk.LEFT, padx=(3, 1) if is_first_in_group else 1)
        
        # Create instrument rows
        for i, instrument in enumerate(instruments):
            # Create a row for each instrument across all beat groups
            for beat_num, beat_frame in enumerate(beat_frames):
                row_frame = tk.Frame(beat_frame, bg="darkgray")
                row_frame.pack(pady=1)
                
                # Instrument label (only on first beat group)
                if beat_num == 0:
                    bg_color = self._get_instrument_color(instrument)
                    tk.Label(
                        row_frame,
                        text=instrument,
                        width=12,
                        anchor="w",
                        bg=bg_color,
                        relief="ridge",
                        borderwidth=1,
                        font=("Bahnschrift", 9)
                    ).pack(side=tk.LEFT, padx=2)
                
                # 4 step buttons for this beat
                for step_in_beat in range(4):
                    step = beat_num * 4 + step_in_beat + 1
                    is_first_in_group = step_in_beat == 0
                    inactive_color = self._get_instrument_color(instrument)
                    
                    btn = tk.Button(
                        row_frame,
                        text="○",
                        width=3,
                        height=1,
                        bg=inactive_color,
                        relief="raised",
                        borderwidth=2 if is_first_in_group else 1,  # Thicker on beats
                        font=("Bahnschrift", 9, "bold" if is_first_in_group else "normal"),
                        activebackground=self._get_instrument_active_color(instrument),
                        command=lambda inst=instrument, s=step: self.toggle_step(inst, s)
                    )
                    
                    # Extra padding before beat starts
                    padx_left = 3 if is_first_in_group else 1
                    btn.pack(side=tk.LEFT, padx=(padx_left, 1), pady=1)
                    
                    self.step_buttons[(instrument, step)] = btn
        
        self._update_grid_display()


    def _get_instrument_color(self, instrument):
        """Return color based on instrument category"""
        instrument_lower = instrument.lower()
        
        # Drums - shades of blue
        drums = ["kick", "snare", "hat-close", "hi-tom", "low-tom", "mid-tom", "crash", "ride"]
        if any(drum in instrument_lower for drum in drums):
            return "#ADD8E6"  # Light blue
        
        # Bass - shades of green
        if any(instrument_lower.startswith(note) for note in ["a", "b", "c", "d", "e", "f", "g"]) and len(instrument) <= 4:
            return "#90EE90"  # Light green
        
        # Guitar - shades of orange (assuming "guitar" in name)
        if "guitar" in instrument_lower:
            return "#FFB347"  # Light orange
        
        # Synth - shades of purple
        if "synth" in instrument_lower:
            return "#DDA0DD"  # Plum
        
        # Default - white
        return "white"

    def _get_instrument_active_color(self, instrument):
        """Return darker color when step is active"""
        base_color = self._get_instrument_color(instrument)
        
        # Map light colors to darker versions
        color_map = {
            "#ADD8E6": "#4682B4",  # Light blue -> Steel blue
            "#90EE90": "#228B22",  # Light green -> Forest green
            "#FFB347": "#FF8C00",  # Light orange -> Dark orange
            "#DDA0DD": "#9370DB",  # Plum -> Medium purple
            "white": "lightblue"   # Default
        }
        
        return color_map.get(base_color, "lightblue")
    
    def _create_legend(self):
        """Add a color legend for instrument categories"""
        legend_frame = tk.Frame(self.window, bg="lightgray", relief="ridge", borderwidth=2)
        legend_frame.pack(side=tk.BOTTOM, fill=tk.X, padx=10, pady=(0, 10))
        
        tk.Label(legend_frame, text="Legend:", font=("Bahnschrift", 10, "bold"), bg="lightgray").pack(side=tk.LEFT, padx=10)
        
        categories = [
            ("Drums", "#ADD8E6", "#4682B4"),
            ("Bass", "#90EE90", "#228B22"),
            ("Guitar", "#FFB347", "#FF8C00"),
            ("Synth", "#DDA0DD", "#9370DB")
        ]
        
        for name, inactive, active in categories:
            # Inactive box
            tk.Label(
                legend_frame, 
                text="○", 
                bg=inactive, 
                width=2, 
                relief="raised", 
                borderwidth=1
            ).pack(side=tk.LEFT, padx=2)
            
            # Active box
            tk.Label(
                legend_frame, 
                text="●", 
                bg=active, 
                width=2, 
                relief="raised", 
                borderwidth=1
            ).pack(side=tk.LEFT, padx=2)
            
            # Label
            tk.Label(legend_frame, text=name, bg="lightgray", font=("Bahnschrift", 9)).pack(side=tk.LEFT, padx=(2, 15))
    
    # In _create_bottom_panel()
    def _create_bottom_panel(self):
        """Playback controls"""
        bottom_frame = tk.Frame(self.window, bg="lightgray", height=80)
        bottom_frame.pack(fill=tk.X, side=tk.BOTTOM, padx=10, pady=10)
        
        # Play/Stop button
        self.play_button = tk.Button(
            bottom_frame,
            text="▶ Play",
            font=("Arial", 14, "bold"),
            bg="green",
            fg="white",
            width=10,
            command=self.toggle_playback
        )
        self.play_button.pack(side=tk.LEFT, padx=10)
        
        # Clear button
        clear_btn = tk.Button(
            bottom_frame,
            text="Clear Pattern",
            font=("Arial", 12),
            command=self.clear_pattern
        )
        clear_btn.pack(side=tk.LEFT, padx=10)
        
        # ← ADD THIS: Playback mode selector
        tk.Label(bottom_frame, text="Playback Mode:", font=("Arial", 11), bg="lightgray").pack(side=tk.LEFT, padx=(20, 5))
        
        self.playback_mode_var = tk.StringVar(value="fadeout")
        mode_selector = ttk.Combobox(
            bottom_frame,
            textvariable=self.playback_mode_var,
            values=["fadeout", "stop"],
            state="readonly",
            width=10
        )
        mode_selector.pack(side=tk.LEFT)
        mode_selector.bind("<<ComboboxSelected>>", self.change_playback_mode)

    def change_playback_mode(self, event=None):
        """Update playback mode"""
        mode = self.playback_mode_var.get()
        self.looper.playback.set_mode(mode)
        print(f"Playback mode: {mode}")
    
    def _play_loop(self):
        """Playback loop (runs in separate thread)"""
        while self.is_playing:
            # Get pattern and calculate timing
            pattern = self.sequencer.current_pattern
            bpm = self.tempo_var.get()
            step_duration = 60 / bpm / 4
            
            # Play through 16 steps
            for step in range(1, 17):
                if not self.is_playing:  # Check if stopped mid-loop
                    break
                
                # Highlight current step
                self._highlight_step(step)
                
                # Get active sounds for this step
                active_sounds = []
                for instrument, steps in pattern.tracks.items():
                    if steps[step - 1] == 1:
                        active_sounds.append(instrument)
                
                # Play them
                if active_sounds:
                    self.looper.playback.play_sounds(active_sounds)
                
                # Wait for next step
                time.sleep(step_duration)
            
            # Clear highlights after loop
            self._clear_step_highlights()

    def _highlight_step(self, step):
        """Highlight all buttons in a step column"""
        for (instrument, s), btn in self.step_buttons.items():
            if s == step:
                # Highlight this column
                value = self.sequencer.current_pattern.tracks[instrument][s - 1]
                if value == 1:
                    # Active step - make it bright/highlighted
                    btn.config(bg="yellow", relief="sunken")
                else:
                    # Inactive step - subtle highlight
                    btn.config(bg="lightyellow", relief="sunken")
            else:
                # Reset other columns
                value = self.sequencer.current_pattern.tracks[instrument][s - 1]
                if value == 1:
                    active_color = self._get_instrument_active_color(instrument)
                    btn.config(bg=active_color, relief="raised")
                else:
                    inactive_color = self._get_instrument_color(instrument)
                    btn.config(bg=inactive_color, relief="raised")

    def _clear_step_highlights(self):
        """Reset all button colors to normal"""
        self._update_grid_display()

    def toggle_step(self, instrument, step):
        """Toggle a step on/off when clicked"""
        current_value = self.sequencer.current_pattern.tracks[instrument][step - 1]
        new_value = 0 if current_value == 1 else 1
        
        # Update pattern
        self.sequencer.current_pattern.tracks[instrument][step - 1] = new_value
        
        # Update button display
        btn = self.step_buttons[(instrument, step)]
        if new_value == 1:
            active_color = self._get_instrument_active_color(instrument)
            btn.config(text="●", bg=active_color)
        else:
            inactive_color = self._get_instrument_color(instrument)
            btn.config(text="○", bg=inactive_color)
    
    def _update_grid_display(self):
        """Refresh all button states from current pattern"""
        for (instrument, step), btn in self.step_buttons.items():
            value = self.sequencer.current_pattern.tracks[instrument][step - 1]
            if value == 1:
                active_color = self._get_instrument_active_color(instrument)
                btn.config(text="●", bg=active_color)
            else:
                inactive_color = self._get_instrument_color(instrument)
                btn.config(text="○", bg=inactive_color)
    
    def toggle_playback(self):
        """Start/stop playback"""
        if not self.is_playing:
            self.is_playing = True
            self.play_button.config(text="■ Stop", bg="red")
            
            # Play in separate thread so GUI doesn't freeze
            play_thread = threading.Thread(target=self._play_loop)
            play_thread.start()
        else:
            self.is_playing = False
            self.play_button.config(text="▶ Play", bg="green")
    
    def _play_loop(self):
        """Playback loop (runs in separate thread)"""
        while self.is_playing:
            self.looper.play_pattern(
                self.sequencer.current_pattern,
                bpm=self.tempo_var.get(),
                num_loops=1
            )
    
    def clear_pattern(self):
        """Clear all steps"""
        self.sequencer.current_pattern.clear()
        self._update_grid_display()
    
    def run(self):
        """Start the GUI"""
        self.window.mainloop()


# Run the app
if __name__ == "__main__":
    SequencerGUI().run()
    