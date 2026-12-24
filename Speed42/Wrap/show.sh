set -e
S=/Applications/SolidCraft.app/Contents/MacOS/solidcraft-cli
cd Speed42/Wrap
for model in Pack-section Wrap-cutaway TRAZE-wrap; do
 color=$model
 if [ "$model" = TRAZE-wrap ]; then color=colors; fi
 "$S" run "$color.json" --in "$model.step" --save "$model.sc" --json-out "/tmp/$model.json" >"/tmp/$model.log" 2>&1
done
"$S" snapshot Wrap-cutaway.sc --out Wrap.png --width 1200 --height 420 --no-grid --no-axes --camera '{"target":[-62.7,0,0],"yaw":0,"pitch":1.53,"distance":190,"fov":0.25}'
"$S" snapshot Pack-section.sc --out Pack.png --width 680 --height 540 --no-grid --no-axes --view right
open -a SolidCraft "$PWD/Wrap-cutaway.sc"
