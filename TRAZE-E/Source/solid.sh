set -e
cd TRAZE-E
S=/Applications/SolidCraft.app/Contents/MacOS/solidcraft-cli
for title in "$@";do
 test -s "Source/$title.json"
 "$S" run Source/$title.json --in CAD/$title.step --save CAD/$title.sc --json-out "/tmp/E-$title.json" >"/tmp/E-$title.log" 2>&1
done
