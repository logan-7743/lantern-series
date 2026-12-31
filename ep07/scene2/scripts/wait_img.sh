# wait up to 170 s for a new line in the spend log. usage: wait_img.sh
L=/Users/loganbishop/Documents/Personal/lantern-series/ep07/scene2/gen/spend.log; n=$(wc -l < $L); for i in $(seq 1 34); do [ $(wc -l < $L) -gt $n ] && break; sleep 5; done; cut -c1-30 $L | tail -n +13; date +%H:%M
