set -e
S=/Applications/SolidCraft.app/Contents/MacOS/solidcraft-cli
cd TRAZE-D
for title in TRAZE-D Inside-D Transmission-D Exploded-D;do
 test -s "Source/$title.json"
 "$S" run Source/$title.json --in CAD/$title.step --save CAD/$title.sc --json-out /tmp/$title.json >/tmp/$title.log 2>&1
done
open -a SolidCraft "$PWD/CAD/Inside-D.sc"
