import subprocess
import sys



# Start NGSpice as a subprocess
ngspice = subprocess.Popen(
    ["docker", "run", "--rm", "-i", "ngspice43"],
    stdin=open("mock.txt", "r"),
    stdout=sys.stdout,
    stderr=sys.stderr,
    text=True,
    bufsize=0,
)

# Send SPICE circuit lines as bytes
commands = """\
.option method=ps\n
V1 1 0 DC 10\n
R1 1 0 1k\n
.tran 1m 10m\n
.end\n
"""

# Write bytes to NGSpice and flush
# ngspice.stdin.write(commands)
# ngspice.stdin.flush()
