# Midi to Micro:Bit

This is a script that you can use to convert a midi file into music for the Micro:Bit.
**Important info**

This script has some limitations that you should know about. First off, it can only play one note at a time, meaning that chords will be merged into one note. Because of this, you should not use complicated midi files as they will sound much worse on the micro:bit.

Second, any air gaps between notes or pauses where no audio would normally be played will play the last note until another note interrupts it. A side effect of this is that two of the same notes played after each other will have no cut, meaning it will sound like one continuous note.

The third thing is that if you want good results, you should look for piano versions of songs as they are often simpler by nature and sound much better on the microbit. Have fun with the script!

---
To run this, you can either download the python file or the exe file according to your preference.


**Windows users**

For windows you should download the .exe file as it is a lot simpler to run. All you need to do is drag and drop your midi file on top of the executable.

This will open a command prompt where you can enter a multiplier for the tempo. The bpm of the original midi does not translate directly to Micro:bit; a multiplier of 1.1 or 1.2 works best in most cases. Press enter to finish converting. You should now see a text file with the same name and location as the midi.


**Linux or powerusers**

To run the python script you will need to install python and the mido library. This can be installed with:
```
pip install mido
```
The script can be run like this:

```
python /path/to/the/script/MidiToMicrobit.py /path/to/midi/MyMidiFile.mid
```
The script will ask for a tempo multiplier. A multiplier of 1.1 or 1.2 works best in most cases. Press enter to finish converting. You should now see a text file with the same name and location as the midi.

You can now open the file to copy and paste the song into MakeCode!
Example songs

**Never Gonna Give You Up!**

https://makecode.microbit.org/_Lk1go66ADhdy

**Megalovania!**

https://makecode.microbit.org/S59347-39865-82670-40449

**『アンコールダンス』/ feat. 重音テトSV** 

https://makecode.microbit.org/S89971-04039-81288-39817


