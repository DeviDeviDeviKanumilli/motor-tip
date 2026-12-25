# TRAZE · Rev J

TRAZE is a portable soft robot designed to extend a fabric tube through confined spaces, steer a camera head around bends and retract along the same path. A single case houses the air supply, reel and stowed robot.

**Current status — unpowered, unpressurized fit study.** The pressure chamber has no working pressure rating. Keep the assembly isolated. Powered operation, pressure trials and human use are outside this release.

![Rev J deployed with the camera at left and station at right](TRAZE-J/Views/Deployed.png)

The deployed CAD shows 240 mm of exposed fabric. The mission target is 3 m through four to six bends. Neither that course nor the 42 mm/s loaded retraction target has been demonstrated.

## Open the current design

| Assembly | SolidCraft | STEP |
|---|---|---|
| Deployed system | [System_J.sc](TRAZE-J/Release/System_J.sc) | [System_J.step](TRAZE-J/Release/System_J.step) |
| Stowed system | [Stowed_J.sc](TRAZE-J/Release/Stowed_J.sc) | [Stowed_J.step](TRAZE-J/Release/Stowed_J.step) |
| Motorized tip | [Tip_J.sc](TRAZE-J/Release/Tip_J.sc) | [Tip_J.step](TRAZE-J/Release/Tip_J.step) |
| Fabric turn | [Crown_test.sc](TRAZE-J/Release/Crown_test.sc) | [Crown_test.step](TRAZE-J/Release/Crown_test.step) |
| Chamber | [Chamber.sc](TRAZE-J/Release/Chamber.sc) | [Chamber.step](TRAZE-J/Release/Chamber.step) |

## Where growth happens

![Side view with the camera nose on the left and the fabric on the right](TRAZE-J/Views/Tip.png)

The **growth point is the crown**, just behind the white steering assembly where the fabric meets the collar. The camera projects about 88 mm ahead of that turn. The straight tip has a 38.1 mm diameter target.

The reel feeds folded fabric forward inside the tube. Air pressure is intended to turn that fabric outward over the crown, adding new outer wall at the advancing end. The wall already laid down should stay roughly stationary against the surroundings. Rolling contacts capture the collar at the crown while allowing fabric to pass. The camera travels with the collar.

## How the tip moves

![Exposed drive with camera at left, roller transmission near the center and gearmotor at right](TRAZE-J/Views/Drive.png)

Selected housings and textile layers are hidden. Read the drive from **right to left**.

| Contact | Intended motion | Open question |
|---|---|---|
| Rear gearmotor → flexible shaft → bevel gears | Transmit torque across the flexible section and redirect it to the roller shafts. | Can the shaft transmit reversal torque repeatedly while bent? |
| Silicone rollers → folded tail | Counter-rotating rollers grip the tail and pull fabric back through the crown. The base reel takes up returning material. | Can the seam and pouch pass without slipping, crushing or jamming? |
| Three winch drums → tendons → bellows | Shortening one side while paying out the others bends the camera head. | How much steering authority remains under load? The earlier 90° pose was a combined static study. |
| Reel → fabric and leads | Coordinate payout with head travel as the spool diameter changes. | Reel coupling, continuous wiring and slack management remain open. |

## What changed in Rev J

![Chamber perimeter seal and folded textile section at the crown](TRAZE-J/Views/Details.png)

The chamber now has a captured perimeter seal, twelve blind lid fastener seats and a separate spindle seal carrier. A digitally capped cavity check found no unintended opening. Physical seals, fastener strength and relief capacity still require qualification.

The tip replaces the old gather disk with a pleated cross section that accounts for the full 101.79 mm wall perimeter, including the location of the seam and pouch. Two CAD volumes reserve space for the transition and turn. Actual cloth may wrinkle, stretch or snag there. The narrowest sampled housing gap is only 0.142 mm.

## Engineering handoff

1. **Start with a passive fabric check.** Use the isolated crown model and a loose, unpressurized specimen with the real seam and empty pouch. Mark the fabric lengthwise and observe both directions. Record fold migration, peak drag, snags and damage. If the seam stalls or folds accumulate, revisit the transition before sizing the drive.
2. **Resolve safety before energizing.** Obtain qualified review of pressure retention, seals, relief, venting, battery protection, isolation, guarding and restart behavior. The dedicated stop button is optional in this design study. Safe shutdown remains required.
3. **Verify motion and integration.** Measure grip, loaded speed, torque and shaft life. Check steering range, tendon anchors and bellows fatigue. Close the wireless power budget, camera, audio, communications, liquid path and controller fault handling.
4. **Release only against evidence.** Reconcile tolerances, assembly order and supplier parts with the hardware. Record results against the [39 audit findings](TRAZE-J/Pending.csv) before claiming mission performance. A final purchasing BOM remains open.

### Working files

The [Rev J engineering notes](TRAZE-J/README.md) cover geometry checks, limits and rebuilds. The [interface schedule](TRAZE-J/Delta.csv) controls thread intent. The [check records](TRAZE-J/Checks) include import warnings. Closed solids establish geometry only.

Open the release files directly for review. SolidCraft files are static imports. For design edits use [Rev J source](TRAZE-J/Source). The [build inputs](TRAZE-J/Inputs) contain the station geometry, straight tip and original audit findings used to regenerate this revision. All current assemblies are in [Release](TRAZE-J/Release).
