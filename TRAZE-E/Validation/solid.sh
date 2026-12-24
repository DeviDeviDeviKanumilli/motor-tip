set -e
S=/Applications/SolidCraft.app/Contents/MacOS/solidcraft-cli
for n in S-bend Sideways Compound; do
 "$S" run Source/Articulated.json --in "Validation/$n.step" --save "Validation/$n.sc" --json-out "/tmp/az-$n.json" >"/tmp/az-$n.log" 2>&1
done
