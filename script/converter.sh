python3 t2w.py
sox -r 500000 -e signed-integer -b 16 -c 1 output.raw -r 22400 output.wav
rm output.raw