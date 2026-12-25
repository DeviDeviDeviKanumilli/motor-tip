set -e
cd TRAZE-J
for title in "$@";do
 /Applications/SolidCraft.app/Contents/MacOS/solidcraft-cli run Source/$title.json --validation off --in Release/$title.step --save Release/$title.sc --json-out Checks/$title.json > Checks/$title.log 2>&1
done
