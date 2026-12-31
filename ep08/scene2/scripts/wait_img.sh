# wait up to 170 s for a new line in the spend log. usage: wait_img.sh
ROOT=${LANTERN_ROOT:-$(cd "$(dirname "${BASH_SOURCE[0]:-$0}")/../../.." && pwd)}; TMPBASE=${LANTERN_TMP:-${TMPDIR:-/tmp}/lantern}
L=$ROOT/ep08/scene2/gen/spend.log; n=$(wc -l < $L); for i in $(seq 1 34); do [ $(wc -l < $L) -gt $n ] && break; sleep 5; done; cut -c1-30 $L | tail -n +13; date +%H:%M
