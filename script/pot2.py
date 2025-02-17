import os
import pty

def run_ngspice_in_docker():
    # Create a pseudo-terminal pair
    master, slave = pty.openpty()

    # Start NGSpice in Docker (make sure ngspice43 exists in Docker)
    pid = os.fork()
    if pid == 0:  # Child process (NGSpice in Docker)
        os.dup2(slave, 0)  # Redirect stdin
        os.dup2(slave, 1)  # Redirect stdout
        os.dup2(slave, 2)  # Redirect stderr
        os.execlp("docker", "docker", "run", "--rm", "-i", "-t", "ngspice43", "-n")  # Run NGSpice inside Docker
    else:  # Parent process (Python)
        os.close(slave)  # Close unused slave end

        # Send NGSpice commands
        os.write(master, b"set ngbehavior=ps\n")
        os.write(master, b"circbyline V1 1 0 DC 10\n")
        os.write(master, b"circbyline R1 1 0 1k\n")
        os.write(master, b"circbyline .tran 1m 10m\n")
        os.write(master, b"circbyline .print v(1)\n")
        os.write(master, b"circbyline .end\n")
        os.write(master, b"run\n")
        os.write(master, b"print v(1)\n")
        os.write(master, b"quit\n")

        # Read output
        while True:
            try:
                output = os.read(master, 1024).decode()
                if not output:
                    break
                print(output, end="")
            except OSError:
                break  # Process exited

        os.close(master)

# Run NGSpice in Docker using pseudo-TTY
run_ngspice_in_docker()
