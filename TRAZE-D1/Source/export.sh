set -e
cd TRAZE-D1
S=/Applications/SolidCraft.app/Contents/MacOS/solidcraft-cli
for title in "$@";do
 test -s "Source/$title.json"
 "$S" run Source/$title.json --in CAD/$title.step --save CAD/$title.sc --json-out "/tmp/D1-$title.json" >"/tmp/D1-$title.log" 2>&1
done
