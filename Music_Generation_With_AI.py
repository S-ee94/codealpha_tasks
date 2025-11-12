# -*- coding: utf-8 -*-
"""
Created on Wed Nov 12 14:55:01 2025

@author: seema
"""

# 
# Libraries - 
# pip install music21 tensorflow numpy scikit-learn


# ------------------------------------------------------------
# AI Music Generation using LSTM (Spyder Compatible)
# ------------------------------------------------------------

# Step 1: Import Libraries
import glob
import numpy as np
from music21 import converter, instrument, note, chord, stream
from sklearn.preprocessing import LabelEncoder
from tensorflow.keras.models import Sequential, load_model
from tensorflow.keras.layers import LSTM, Dense, Dropout, Activation
from tensorflow.keras.utils import to_categorical
import random
import os

# ------------------------------------------------------------
# Step 2: Load and Preprocess MIDI Files
# ------------------------------------------------------------

def load_midi_files(midi_path="data/midi/*.mid"):
    notes = []
    files = glob.glob(midi_path)
    print(f"Found {len(files)} MIDI files...")

    for file in files:
        try:
            midi = converter.parse(file)
            print(f"Parsing: {os.path.basename(file)}")
        except Exception as e:
            print(f"Error parsing {file}: {e}")
            continue

        notes_to_parse = None
        try:
            parts = instrument.partitionByInstrument(midi)
            notes_to_parse = parts.parts[0].recurse()
        except:
            notes_to_parse = midi.flat.notes

        for element in notes_to_parse:
            if isinstance(element, note.Note):
                notes.append(str(element.pitch))
            elif isinstance(element, chord.Chord):
                notes.append('.'.join(str(n) for n in element.normalOrder))

    print(f"Total notes extracted: {len(notes)}")
    return notes

# ------------------------------------------------------------
# Step 3: Prepare Sequences for Training
# ------------------------------------------------------------

def prepare_sequences(notes, seq_length=100):
    encoder = LabelEncoder()
    encoded = encoder.fit_transform(notes)
    vocab_size = len(set(encoded))

    network_input = []
    network_output = []

    for i in range(len(encoded) - seq_length):
        sequence_in = encoded[i:i + seq_length]
        sequence_out = encoded[i + seq_length]
        network_input.append(sequence_in)
        network_output.append(sequence_out)

    X = np.reshape(network_input, (len(network_input), seq_length, 1)) / float(vocab_size)
    y = to_categorical(network_output, num_classes=vocab_size)

    print(f"Total training sequences: {len(X)}")
    return X, y, vocab_size, encoder, network_input

# ------------------------------------------------------------
# Step 4: Build LSTM Model
# ------------------------------------------------------------

def create_model(input_shape, vocab_size):
    model = Sequential()
    model.add(LSTM(512, input_shape=input_shape, return_sequences=True))
    model.add(Dropout(0.3))
    model.add(LSTM(512))
    model.add(Dense(256))
    model.add(Dropout(0.3))
    model.add(Dense(vocab_size))
    model.add(Activation('softmax'))
    model.compile(loss='categorical_crossentropy', optimizer='rmsprop')
    model.summary()
    return model

# ------------------------------------------------------------
# Step 5: Train Model
# ------------------------------------------------------------

def train_model(model, X, y, epochs=20, batch_size=64):
    model.fit(X, y, epochs=epochs, batch_size=batch_size)
    model.save("music_generator_model.h5")
    print("Model saved as music_generator_model.h5")

# ------------------------------------------------------------
# Step 6: Generate New Music
# ------------------------------------------------------------

def generate_music(model, network_input, encoder, vocab_size, output_length=200):
    start = np.random.randint(0, len(network_input)-1)
    pattern = network_input[start]
    output_notes = []

    for note_index in range(output_length):
        prediction_input = np.reshape(pattern, (1, len(pattern), 1)) / float(vocab_size)
        prediction = model.predict(prediction_input, verbose=0)
        index = np.argmax(prediction)
        result = encoder.inverse_transform([index])[0]
        output_notes.append(result)
        pattern = np.append(pattern, index)
        pattern = pattern[1:]
    return output_notes

# ------------------------------------------------------------
# Step 7: Convert Notes to MIDI
# ------------------------------------------------------------

def save_to_midi(output_notes, filename="generated_music.mid"):
    offset = 0
    output_notes_obj = []

    for pattern in output_notes:
        if ('.' in pattern) or pattern.isdigit():
            notes_in_chord = [note.Note(int(n)) for n in pattern.split('.')]
            new_chord = chord.Chord(notes_in_chord)
            new_chord.offset = offset
            output_notes_obj.append(new_chord)
        else:
            new_note = note.Note(pattern)
            new_note.offset = offset
            output_notes_obj.append(new_note)
        offset += 0.5

    midi_stream = stream.Stream(output_notes_obj)
    midi_stream.write('midi', fp=filename)
    print(f"Generated music saved as {filename}")

# ------------------------------------------------------------
# Step 8: Run the Entire Pipeline
# ------------------------------------------------------------

if __name__ == "__main__":
    # Step 1: Load Data
    notes = load_midi_files(r"E:\seema\Documents\Internships\Code Alpha\Music_Project\data\midi\*.mid")

    # Step 2: Preprocess
    X, y, vocab_size, encoder, network_input = prepare_sequences(notes)

    # Step 3: Build Model
    model = create_model((X.shape[1], X.shape[2]), vocab_size)

    # Step 4: Train
    train_model(model, X, y, epochs=20, batch_size=64)

    # Step 5: Generate Music
    generated_notes = generate_music(model, network_input, encoder, vocab_size)

    # Step 6: Save as MIDI
    save_to_midi(generated_notes, 
              filename=r"E:\seema\Documents\Internships\Code Alpha\Music_Project\data\midi\generated_music.mid")


# ------------------------------------------------------------
# Step 9: Automatically play the generated MIDI file (Windows)
# ------------------------------------------------------------
import os
import time
midi_file = r"E:\seema\Documents\Internships\Code Alpha\Music_Project\data\midi\generated_music.mid"

# Wait a second to ensure file is saved
time.sleep(1)

# Try to open with default MIDI player (VLC / Windows Media Player)
print(f"Playing generated MIDI file: {midi_file}")
os.startfile(midi_file)




















