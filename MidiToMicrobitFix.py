import mido
import os
import sys
import time
import math

def midi_to_freq(note):
    # Standard formula for MIDI note to frequency in Hz
    return int(440 * 2 ** ((note - 69) / 12))

def main():
    # 1. Handle File Input
    if len(sys.argv) > 1:
        midi_file = sys.argv[1]
    else:
        midi_file = input("Enter the path to the MIDI file: ").strip('"') # Strip quotes if dragged/dropped

    if not os.path.exists(midi_file):
        print(f'Error: File not found at {midi_file}')
        input('Press Enter to exit...')
        return

    try:
        # 2. Parse MIDI Data
        mid = mido.MidiFile(midi_file)
        ticks_per_beat = mid.ticks_per_beat
        
        # Default MIDI tempo is 500,000 microseconds per beat (120 BPM)
        tempo_us_per_beat = 500000
        for track in mid.tracks:
            for msg in track:
                if msg.type == 'set_tempo':
                    tempo_us_per_beat = msg.tempo
                    break

        ms_per_tick_midi = tempo_us_per_beat / (ticks_per_beat * 1000)
        
        # 3. Handle Tempo Multiplier
        print('\nThe tempo on the MIDI file may not translate to micro:bit correctly.')
        user_input = input('Enter tempo multiplier (1.0 = original, 0.5 = half speed, 2.0 = double speed) [Default 1.0]: ')
        
        try:
            tempo_multiplier = float(user_input) if user_input.strip() != "" else 1.0
        except ValueError:
            print("Invalid input. Using default 1.0.")
            tempo_multiplier = 1.0

        ms_per_tick = ms_per_tick_midi / tempo_multiplier

        # 4. Prepare Output Path
        exe_dir = os.path.dirname(os.path.abspath(sys.executable if getattr(sys, 'frozen', False) else __file__))
        midi_filename = os.path.basename(midi_file)
        output_filename = os.path.splitext(midi_filename)[0] + '.txt'
        output_filepath = os.path.join(exe_dir, output_filename)

        # 5. Process Notes
        all_notes = []
        for track in mid.tracks:
            abs_time = 0
            for msg in track:
                abs_time += msg.time
                # Filter for actual notes within standard piano range
                if msg.type == 'note_on' and msg.velocity > 0 and (21 <= msg.note <= 108):
                    all_notes.append([abs_time, msg.note])
        
        all_notes.sort() # Ensure notes are chronological

        processed_notes = []
        max_duration_ms = ticks_per_beat * 4 * ms_per_tick # Limit note length to 1 bar

        for i in range(len(all_notes)):
            start_time, note = all_notes[i]
            
            # Calculate duration by looking at the start of the next note
            if i < len(all_notes) - 1:
                duration_ticks = all_notes[i + 1][0] - start_time
            else:
                duration_ticks = ticks_per_beat # Default for the very last note
            
            duration_ms = int(duration_ticks * ms_per_tick)
            duration_ms = min(duration_ms, max_duration_ms)
            
            if duration_ms > 0:
                processed_notes.append((note, duration_ms))

        # 6. Write to File
        with open(output_filepath, 'w') as outfile:
            outfile.write('// Script made by Sonicblaston\n')
            outfile.write('// To run this code, paste it into JavaScript in the MakeCode editor\n')
            outfile.write(f'// Tempo multiplier: {tempo_multiplier}\n\n')
            
            for note, dur in processed_notes:
                freq = midi_to_freq(note)
                # Formats for micro:bit music.playTone(frequency, duration)
                outfile.write(f'music.playTone({freq}, {dur});\n')

        print(f'\nSuccess! Wrote {len(processed_notes)} notes to: {output_filepath}')
        input('Press Enter to exit...')

    except Exception as e:
        print(f'An error occurred: {e}')
        input('Press Enter to exit...')

if __name__ == '__main__':
    main()