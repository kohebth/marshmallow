FROM ubuntu:22.04

ENV NGSPICE_VERSION=43

RUN echo v_ngspice=$NGSPICE_VERSION
RUN echo n_core=$(nproc)

RUN apt update

RUN apt install -y \
  build-essential libxaw7-dev libreadline-dev libfftw3-dev bison flex \
  libx11-dev libtool libgd-dev automake git pkg-config wget curl

RUN curl -fSL https://github.com/imr/ngspice/archive/ngspice-$NGSPICE_VERSION.tar.gz -o ngspice.tar.gz

# --prefix=/ \                         # Install path
# --enable-xspice \                    # Enable XSPICE interface (for .cm files)
# --enable-cider \                     # Enable CIDER (mixed device/circuit simulation)
# --enable-openmp \                    # Enable OpenMP support (for multithreading)
# --enable-ps \                        # Enable plotting using PostScript
# --enable-predictor \                 # Enable new predictor algorithm (experimental)
# --enable-debug \                     # Enable debugging support
# --enable-shared \                    # Build shared libraries
# --enable-static \                    # Build static libraries
# --enable-readline \                  # Enable readline support for CLI
# --disable-debug \                    # Disable debug code for smaller build
# --with-readline=yes \                # Force readline usage
# --with-x \                           # Enable GUI (X11) plotting support
# --with-ngshared \                    # Build as libngspice shared library (for embedding)
# --with-editline=no \                 # Don't use editline (alternative to readline)

RUN mkdir -p /usr/src \
    && tar -zxC /usr/src -f ngspice.tar.gz \
    && rm ngspice.tar.gz \
    && cd /usr/src/ngspice-ngspice-$NGSPICE_VERSION \
    && ./autogen.sh \
    && ./configure \
        --prefix=/opt/ngspice/43 \
	--enable-relpath \
        --enable-xspice \
        --enable-cider \
        --enable-openmp \
        --enable-ps \
        --enable-predictor \
        --enable-readline \
        --disable-debug \
	--enable-klu \
        --with-readline=yes \
        --with-x \
        --with-editline=no \
    && make -j$(nproc) \
    && make install

#RUN ldd /appimage-root/usr/local/bin/ngspice

# Set Ngspice as default command
ENTRYPOINT ["/usr/bin/bash"]

