# shellcheck shell=bash disable=SC2034,SC2154 # the variables are shared with mise-tasks/pack and toolchain/sdl.sh
# What mise-tasks/pack does its own way on Linux.

python=python3

# SDL is built from its own source, which opens the display and sound libraries only where a player's system has them;
# a distribution's build does not load without every one of them. Leaves the source in $sdl_src.
prepare_sdl() {
    # Kept between packs, and built again when the source or how it is built changes. What would otherwise be built in
    # only on a host that happens to have it is switched off by name. cmake takes the compiler from CC, as pomar does, so
    # a host needs one compiler for all of the package. It is not given CC's flags for the linker: clang warns of them
    # where it only compiles, and some of SDL's checks take a warning for a feature that is missing.
    local flags=(-DCMAKE_BUILD_TYPE=Release -DSDL_SHARED=ON -DSDL_STATIC=OFF -DSDL_TEST_LIBRARY=OFF
        -DSDL_SNDIO=OFF -DSDL_JACK=OFF -DSDL_LIBURING=OFF -DSDL_HIDAPI_LIBUSB=OFF)
    local sdl cc
    # shellcheck disable=SC2001 # the shell's own patterns do not end at a space
    cc=$(sed 's/ -Wl,[^ ]*//g' <<< "$CC")
    sdl=$HAS_OUT/sdl/$(printf '%s\n' "$sdl_source_sha256" "$cc" "${flags[@]}" | sha256sum | cut -c1-12)
    if [[ ! -d $sdl ]]; then
        local archive work=$sdl.partial config support
        archive=$(sdl_fetch "SDL3-$sdl_version.tar.gz" "$sdl_source_sha256")
        rm -rf "$work"
        mkdir -p "$work/src"
        tar -xzf "$archive" -C "$work/src" --strip-components=1
        # the source's folder is kept out of the library, so that where it was built does not show in it
        CC=$cc cmake -S "$work/src" -B "$work/build" "${flags[@]}" -DCMAKE_C_FLAGS="-ffile-prefix-map=$work=sdl" > "$work/configure.log" ||
            fail "SDL does not configure; see $work/configure.log"
        # A header the host lacks leaves its support out of SDL without a word, and the game then has no window or no
        # sound; libdecor gives a window its frame on Wayland. Such a build is not kept.
        config=$(find "$work/build" -name SDL_build_config.h)
        for support in SDL_VIDEO_DRIVER_X11 SDL_VIDEO_DRIVER_WAYLAND SDL_VIDEO_OPENGL_GLX SDL_VIDEO_OPENGL_EGL \
            SDL_AUDIO_DRIVER_PULSEAUDIO SDL_AUDIO_DRIVER_PIPEWIRE SDL_AUDIO_DRIVER_ALSA HAVE_LIBDECOR_H; do
            grep -q "^#define $support 1" "$config" ||
                fail "SDL was built without $support: install the headers toolchain/apt-packages.txt names"
        done
        cmake --build "$work/build" --parallel 4 > "$work/build.log" || fail "SDL does not build; see $work/build.log"
        mv "$work" "$sdl"
    fi
    sdl_src=$sdl/src
    sdl_build=$sdl/build
    sdl_library=libSDL3.so.0
    sdl_file=$sdl_build/$sdl_library
}

# The programs look for their libraries in their own folder first. Of the linkers, only GNU ld takes that run path from
# the environment, so pomar is kept from picking a faster one.
prepare_link() {
    # shellcheck disable=SC2016 # $ORIGIN is the loader's word, not the shell's
    export LD_RUN_PATH='$ORIGIN' POMAR_NO_FAST_LD=1
}

check_programs() {
    # the SDL the client was linked against is the system's, and is to be the one packed
    local linked linked_version
    linked=$(ldd "$out/build/client" | awk '$1 == "libSDL3.so.0" { print $3 }')
    linked_version=$("$python" -I -c 'import ctypes, sys
v = ctypes.CDLL(sys.argv[1]).SDL_GetVersion()
print(f"{v // 1000000}.{v // 1000 % 1000}.{v % 1000}")' "$linked")
    [[ $linked_version == "$sdl_version" ]] ||
        fail "the client is linked against SDL $linked_version ($linked), and SDL $sdl_version is packed"
    # shellcheck disable=SC2016
    readelf -d "$folder/horse-and-sword" | grep -q 'runpath: \[\$ORIGIN\]' || fail "the client has no \$ORIGIN run path"
    # Nothing shipped may fail to load for want of a library: beside SDL3, only the C library's own files.
    local shipped=("$folder/horse-and-sword" "$folder/horse-and-sword-server" "$folder/$sdl_library") needed others
    needed=$(readelf -d "${shipped[@]}" | sed -n 's/.*(NEEDED).*\[\(.*\)\]/\1/p' | sort -u)
    others=$(grep -Ev '^(libSDL3\.so\.0|libc\.so\.6|libm\.so\.6|libdl\.so\.2|libpthread\.so\.0|librt\.so\.1|ld-linux-x86-64\.so\.2)$' <<< "$needed" || true)
    [[ -z $others ]] || fail "a player's system would have to bring: ${others//$'\n'/ }"
    # The oldest C library that will do is read from the programs and not written down, where it would go stale.
    glibc=$(objdump -T "${shipped[@]}" | grep -o 'GLIBC_[0-9.]*' | sed 's/GLIBC_//' | sort -uV | tail -n 1)
}

# The parts of this SDL with licences of their own, beside the ones both systems' have.
system_notices() {
    notice "$sdl_src/src/libm/e_exp.c" "Sun Microsystems" > "$folder/licences/SDL3-libm.txt"
    notice "$sdl_src/src/video/x11/edid.h" "Permission is hereby granted" > "$folder/licences/SDL3-edid.txt"
    notice "$sdl_src/src/events/imKStoUCS.c" "Permission is hereby granted" > "$folder/licences/SDL3-imKStoUCS.txt"
    notice "$sdl_src/src/video/x11/xsettings-client.c" "Permission to use, copy" > "$folder/licences/SDL3-xsettings.txt"
    notice "$sdl_src/src/filesystem/unix/SDL_sysfilesystem.c" "Red Hat" > "$folder/licences/SDL3-xdg-user-dirs.txt"
    # the code made from the Wayland protocols carries the notice of the protocol it was made from
    local protocols=("$sdl_build"/wayland-generated-protocols/*-protocol.c) protocol
    for protocol in "${protocols[@]}"; do
        [[ $protocol == *-client-protocol.c ]] && continue
        echo "${protocol##*/}"
        notice "$protocol" "Copyright"
        echo
    done > "$folder/licences/SDL3-wayland-protocols.txt"
}

fill_readme() {
    readme=${readme//@GLIBC@/$glibc}
}

# Only Windows reads a program's manifest.
add_manifest() {
    :
}
