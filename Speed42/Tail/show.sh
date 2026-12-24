set -e
S=/Applications/SolidCraft.app/Contents/MacOS/solidcraft-cli
python3 Speed42/Tail/views.py
cd Speed42/Tail
"$S" run colors.json --in TRAZE-loaded.step --save TRAZE-loaded.sc --json-out /tmp/t95.json > /tmp/t95log 2>&1
"$S" run cutaway.json --in TRAZE-loaded.sc --save Tail-path.sc --json-out /tmp/t95cut.json
open -a SolidCraft "$PWD/Tail-path.sc"
"$S" snapshot Tail-path.sc --out Route.png --width 1100 --height 360 --no-grid --no-axes --camera '{"target":[-62.7,0,0],"yaw":0,"pitch":1.54,"distance":190,"fov":0.25}'
"$S" run section.json --in Nip-section.step --save Nip-section.sc --json-out /tmp/nip95.json
"$S" snapshot Nip-section.sc --out Section.png --width 660 --height 560 --no-grid --no-axes --view right
