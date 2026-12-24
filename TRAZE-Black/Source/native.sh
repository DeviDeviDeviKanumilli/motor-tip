set -e
cd TRAZE-Black
for title in Portable Carry Access Layout;do
 /Applications/SolidCraft.app/Contents/MacOS/solidcraft-cli run Source/$title.json --in CAD/$title.step --save CAD/$title.sc --json-out Checks/$title.json >Checks/$title.log 2>&1
done
