#!/bin/bash
# alle vaste beelden naar renders/, drie tegelijk
cd "$(dirname "$0")"; printf '%s\n' "zuivelstraat 215,36 .1 1600x1080" "voorgevel 225,38 0 1700x1050" "ingang 235,40 .1 1400x1200" "poort 215,36 .1 1500x1150" "wouwsestraat 195,42 0 1600x1150" "straat_oost 160,40 0 1600x1150" "lucht_voor 225,42 -.1 1600x1200" "lucht_achter 150,45 -.1 1600x1200" "binnenplaats 205,58 .9 1300x1200" "details 238,40 0 1400x1300" "kroonlijst 235,40 0 1500x1150" "dak 230,40 -.1 1500x1150" "boven 200,45 -.1 1200x1400" |
xargs -P 3 -L 1 sh -c './render.sh --camera $0 --zon $1 --licht=$2 --formaat $3 --samples ${SAMPLES:-72} >/dev/null 2>&1 && echo $0'
