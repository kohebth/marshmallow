FROM alpine:latest

LABEL maintainer="Andreas Karlsson <andreas@kodbruket.se>"

ENV NGSPICE_VERSION=43

RUN echo $NGSPICE_VERSION

RUN apk add --no-cache --virtual .build-deps \
    autoconf \
    automake \
    bison \
    curl \
    flex \
    g++ \
    readline-dev \
    libx11-dev \
    libxaw-dev \
    libtool \
    make

RUN curl -fSL https://github.com/imr/ngspice/archive/ngspice-$NGSPICE_VERSION.tar.gz -o ngspice.tar.gz 
RUN mkdir -p /usr/src \
    && tar -zxC /usr/src -f ngspice.tar.gz \
    && rm ngspice.tar.gz \
    && cd /usr/src/ngspice-ngspice-$NGSPICE_VERSION \
    && ./autogen.sh \
    && ./configure \
    && make \
    && make install DESTDIR=/appimage-root

RUN ldd /appimage-root/usr/local/bin/ngspice

# Set Ngspice as default command
ENTRYPOINT ["ngspice"]

