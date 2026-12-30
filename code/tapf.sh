# tap.sh saida "consulta"
for k in 1 2 3 4 5 6; do L=$(curl -s -m 20 -D - -o /dev/null "https://gea.esac.esa.int/tap-server/tap/async" --data-urlencode REQUEST=doQuery --data-urlencode LANG=ADQL --data-urlencode FORMAT=csv --data-urlencode PHASE=RUN --data-urlencode "QUERY@$2" | tr -d '\r' | awk 'tolower($1)=="location:"{print $2}'); [ -n "$L" ] && break; sleep 3; done
for k in $(seq 14); do P=$(curl -s -m 10 "$L/phase"); case "$P" in COMPLETED*|ERROR*) break;; esac; sleep 5; done
case "$P" in COMPLETED*) curl -sL -m 30 "$L/results/result" -o "$1"; echo "$1 $(wc -l < $1)";; *) echo "$1 $P $L"; curl -s -m 10 "$L/error" | head -c 500;; esac
