import tkinter as tk
import pygame.mixer  # Import pygame.mixer for playing audio

class DrumMachineApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Drum Machine")

        # Initialize pygame mixer
        pygame.mixer.init()

        # Dictionary mapping drum names to their corresponding sound files
        self.drum_sounds = {
            'Kick': 'sounds/hh.mp3',
            'Snare': 'sounds/mach.mp3',
            'Hi-Hat': 'sounds/ca.mp3'
            # Add more drum sounds here as needed
        }

        # Create buttons for each drum sound
        self.create_drum_buttons()

    def create_drum_buttons(self):
        # Create buttons for each drum sound in self.drum_sounds
        for drum_name, sound_file in self.drum_sounds.items():
            button = tk.Button(self.root, text=drum_name, width=10, height=2,
                               command=lambda sf=sound_file: self.play_sound(sf))
            button.pack(pady=5)

    def play_sound(self, sound_file):
        try:
            # Load and play the selected sound file using pygame.mixer
            sound = pygame.mixer.Sound(sound_file)
            sound.play()
        except pygame.error:
            print(f"Error: Could not load sound file {sound_file}")

if __name__ == "__main__":
    # Create the Tkinter root window
    root = tk.Tk()
    app = DrumMachineApp(root)
    root.mainloop()