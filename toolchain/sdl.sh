# shellcheck shell=bash disable=SC2034 # the pins are used by the scripts that source this
# The SDL the game is built against and packed with, on both systems. Debian's package, which the Linux builds link,
# is pinned in toolchain/apt-packages.txt and the Linux pack fails where it differs. Sourced after toolchain/env.sh.

sdl_version=3.2.10
sdl_source_sha256=f87be7b4dec66db4098e9c167b2aa34e2ca10aeb5443bdde95ae03185ed513e0
# SDL's own package for MSVC
sdl_windows_sha256=afcfafc7e389e048c3693e11fe645ea84392c35673e4f201fe21ac513719935d

# sdl_fetch FILE SHA256: the release's FILE, fetched once into $HAS_OUT/sdl; prints where it is
sdl_fetch() {
    local file=$HAS_OUT/sdl/$1 pin="$2  "
    # in its place only once it is what is pinned, so that a fetch that broke off costs one more fetch
    if ! { [[ -f $file ]] && echo "$pin$file" | sha256sum --check --status; }; then
        mkdir -p "$HAS_OUT/sdl"
        curl -fsSL -o "$file.partial" "https://github.com/libsdl-org/SDL/releases/download/release-$sdl_version/$1" ||
            return 1
        echo "$pin$file.partial" | sha256sum --check --status || {
            echo "$file.partial is not the pinned $1" >&2
            return 1
        }
        mv "$file.partial" "$file"
    fi
    echo "$file"
}

# sdl_windows: unpacks SDL's package for MSVC, where SDL3.lib to link and SDL3.dll to run are in lib/x64; prints its folder
sdl_windows() {
    local folder=$HAS_OUT/sdl/SDL3-$sdl_version archive
    archive=$(sdl_fetch "SDL3-devel-$sdl_version-VC.zip" "$sdl_windows_sha256") || return 1
    rm -rf "$folder"
    # Windows' own tar reads a zip; Git Bash's tar does not, and it need not bring unzip.
    "$(cygpath -u "$SYSTEMROOT")/System32/tar.exe" -xf "$(cygpath -w "$archive")" -C "$(cygpath -w "$HAS_OUT/sdl")" ||
        return 1
    echo "$folder"
}
