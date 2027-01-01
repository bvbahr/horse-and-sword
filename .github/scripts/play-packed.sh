#!/usr/bin/env bash
# Unpacks the Linux zip where a player might and plays from it as unpacked: alone, and against its server by the line
# that prints. What a player's machine lacks has to show, so it is for a system that has what a desktop has and no more.
# The release makes one of an Ubuntu container, and so can any machine with Docker, from the repo's root:
#   docker run --rm -v "$PWD/.github/scripts:/trial:ro" -v /folder/of/the/zip:/zips:ro ubuntu:24.04 bash -c \
#       'apt-get update && grep -v "^#" /trial/desktop-packages.txt | xargs apt-get install -y --no-install-recommends &&
#        /trial/play-packed.sh /zips/horse-and-sword-linux-x86_64.zip'
set -euo pipefail
shopt -s inherit_errexit nullglob

zip=$(realpath -- "${1:?usage: play-packed.sh ZIP}")
# the client draws on a display, which a container has none of
if [[ -z ${DISPLAY:-} ]]; then
    # not exec'd: as a container's first process xvfb-run does not hear that its X server is up, and waits for ever
    xvfb-run -a "$0" "$zip"
    exit
fi

# the longest any one thing is waited for
deadline_s=300

work=$(mktemp -d)
logs=$work/played
server=
why="a step failed"

# On every way out, so that a failure shows what the programs said.
finish() {
    local status=$? log
    [[ -z $server ]] || kill -KILL "$server" 2> /dev/null || true
    for log in "$logs"/*; do
        echo "--- ${log##*/}"
        cat "$log"
    done
    rm -rf "$work"
    ((status == 0)) || echo "play-packed: $why" >&2
}
trap finish EXIT

fail() {
    why=$*
    exit 1
}

# logged RUN PROGRAM...: runs it with what it says in logs named after the run.
logged() {
    local run=$1
    shift
    timeout -k 10 "$deadline_s" "$@" > "$logs/$run.out" 2> "$logs/$run.err"
}

# play RUN PROGRAM...: a client that is to get a battle to draw and end well.
play() {
    logged "$@" || fail "$1 exited with $?"
    grep -q 'first snapshot' "$logs/$1.err" || fail "$1 did not play"
}

# Waits until the server has said what matches.
told() {
    local until=$((SECONDS + deadline_s))
    until grep -qE "$1" "$logs/server.err"; do
        { kill -0 "$server" 2> /dev/null && ((SECONDS < until)); } || fail "the server did not say '$1'"
        sleep 0.2
    done
}

# a space and letters outside ASCII, as in many a player's own folders
unpacked="$work/spel för två"
folder=$unpacked/horse-and-sword
elsewhere=$work/elsewhere
mkdir "$unpacked" "$elsewhere" "$logs"
unzip -q "$zip" -d "$unpacked"
echo "${zip##*/}: $(stat -c %s "$zip") bytes, and in it"
find "$folder" -type f -printf '%9s  %P\n' | sort -k 2

# the release is packed from a checkout as committed, so the player text has to name that commit and nothing more
grep -qE 'source of these programs is commit [0-9a-f]+ of ' "$folder/README.txt" ||
    fail "the player text names no clean commit: $(grep 'source of these programs' "$folder/README.txt" || true)"

# an SDL3 of this system's would stand in for one the zip lacks
unset LD_LIBRARY_PATH LD_PRELOAD
libraries=$(ldconfig -p)
[[ $libraries != *libSDL3* ]] || fail "this system has an SDL3 of its own, so it cannot try the zip's"

# alone, as a double click starts it but for the frames, from a folder that has no content
cd "$elsewhere"
play alone "$folder/horse-and-sword" --frames 120

cd "$folder"
# the player text's own line to host by, with this machine's address as the text says to find it
address=$(hostname -I | awk '{ print $1 }')
[[ -n $address ]] || fail "hostname -I prints no address"
hosting=$(grep -m 1 -o '\./horse-and-sword-server .*YOUR-ADDRESS.*' README.txt) || fail "the player text has no line to host by"
hosting=${hosting//YOUR-ADDRESS/$address}

# Lines are typed through a shell, so that their quotes are read as in a terminal. The exec leaves the program in the
# shell's place, to be ended by its number.
echo "typed in the game's folder: $hosting"
bash -c "exec $hosting --seconds $deadline_s" > "$logs/server.out" 2> "$logs/server.err" &
server=$!

told 'to join from another machine, type: '
line=$(sed -n 's/.*to join from another machine, type: //p' "$logs/server.err")
echo "typed in the game's folder: $line"
# as few frames as alone
play joined bash -c "exec $line --frames 120"
# a line that went wrong could have started a battle of the client's own
told 'host: seat [0-9]+ taken by '
told 'host: saved tick'

# ended with no chance to save, so that only what it saved while running is left to go on from
kill -KILL "$server"
wait "$server" 2> /dev/null || true
server=

# the battle goes on from that save
logged resumed bash -c "exec $hosting --seconds 1 --resume battle.save" || fail "the resumed server exited with $?"
grep -q 'host: resumed from' "$logs/resumed.err" || fail "the battle did not go on from its save"
echo "play-packed: played alone and against its server, and went on from the save"
