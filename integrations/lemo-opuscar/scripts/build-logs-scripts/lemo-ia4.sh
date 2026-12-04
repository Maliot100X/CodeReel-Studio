set -u
NR=/workspace/anim-kits/lemo-opuscar/styles/newsreel/demo/raw
UA='lemo-opuscar-demo/1.0'
dl(){ echo "GET $2"; curl -fL --retry 4 --retry-delay 3 -C - -A "$UA" --max-time 600 -o "$1" "$2" && echo "OK $1 $(wc -c < "$1")" || echo "FAIL $2"; }
dl $NR/ford_mandancing.mp4 https://archive.org/download/fc-fc-2307a-b/fc-fc-2307a-b.mp4
dl $NR/ford_botsford.mp4 https://archive.org/download/fc-fc-2292a-c/fc-fc-2292a-c.mp4
dl $NR/ford_orchestra.mp4 https://archive.org/download/fc-fc-2275a-b/fc-fc-2275a-b.mp4
mkdir -p $NR/goodmorning
dl $NR/goodmorning/goodmorning0000unse_jp2.zip https://archive.org/download/goodmorning0000unse/goodmorning0000unse_jp2.zip
echo IA4_DONE
