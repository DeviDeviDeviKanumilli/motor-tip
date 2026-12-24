set -e
cd TRAZE-Base
for title in Station Inside Air_train Pump Reel Liquid;do
 /Applications/SolidCraft.app/Contents/MacOS/solidcraft-cli run Source/$title.json --in CAD/$title.step --save CAD/$title.sc --json-out Checks/$title.json >Checks/$title.log 2>&1
done
