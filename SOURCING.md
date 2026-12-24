# Rev A • motor and bearing selection

Selection prioritizes 38.1 mm OD, positive load margin, loaded speed, available assembly length and published dimensions. No purchase or custom quotation has been placed.

## Eight bearings

Use [EZO MR52ZZ at MISUMI](https://in.misumi-ec.com/vona2/detail/221000528976/?HissuCode=MR52ZZ), double shielded, 2 mm bore × 5 mm OD × 2.5 mm wide. Four in the collar and four in the nip. The open MR52 and the [Minebea DDL-520ZZ](https://product.minebeamitsumi.com/en/product/category/bearing/miniature_small/parts/DDL520ZZ.html) have different widths. Verify fit with a pocket coupon and a measured 2 mm shaft.

## One roller motor

[Pololu #3042](https://www.pololu.com/product/3042/specs) is the preferred 12 V bench candidate if growth speed is important. [Pololu #3043](https://www.pololu.com/product/3043/specs) is the slower alternative. Both have a 10 × 12 mm cross-section. Reserve 26 mm plus 10 mm for the shaft until the [drawing](https://www.pololu.com/file/0J1487/pololu-micro-metal-gearmotors_rev-6-0.pdf#page=7) and sample resolve the rounded catalog lengths. Allow additional space for terminals.

| Model | No load rpm | Maximum efficiency rpm | Torque at that point, kgf·cm | Extrapolated stall, kgf·cm |
|---|---:|---:|---:|---:|
| 3042 | 220 | 170 | 0.42 | 1.8 |
| 3043 | 160 | 120 | 0.56 | 2.5 |

The handoff estimates 0.55 kgf·cm at the rollers. With 80% transmission efficiency and 1:1 drive that requires 0.69 kgf·cm at the gearbox. Neither maximum-efficiency point meets that requirement. A **2:1 right-angle reduction** on #3042 would project 0.67 kgf·cm at 85 roller rpm at that operating point. This corresponds to 35.6 mm/s relative to the nip. Even unloaded it would limit growth to 46.1 mm/s. A 1.5:1 reduction on #3043 gives about the same torque at 80 roller rpm. These are screening estimates, not continuous ratings. Check loaded current, temperature and shaft load over a full retract cycle. Do not size for stall.

## Three winch drives

[ZHAOWEI ZWBMD006006-711](https://www.zwgearbox.com/metal-planetary-gearbox/6mm-metal-planetary-gearbox) is the preferred request for quotation. Specify brushed coreless, metal, rolling bearing and a winding compatible with the available regulated supply. Request a dimensional drawing and torque-speed/current chart for the **complete gearmotor**. The supplier lists 16.9 mm gearbox length and 30.9 mm overall for this family, with an 11–42 rpm range on the 711 row. Its two tables disagree on gearbox capacity (330 vs 600 gf·cm). Neither establishes continuous motor output. The 952 variant trades speed for reduction. 

At 14.5 mm anchor radius, 60° needs up to 15.18 mm line travel. A Ø4 drum needs 29–36 loaded rpm for a 2.5–2.0 s move. A single loaded tendon delivering 0.34 kgf·cm at 75% efficiency needs 0.063 kgf·cm motor torque before pretension. Request at least 0.13 kgf·cm at 30 rpm for a preliminary 2× margin and test with actual spine stiffness. A 30.9 mm body cannot occupy the present 22 mm motor pocket. Check if L1 includes the shaft before resizing the bulkhead. Reject the [NFP 700:1](https://nfpmotor.com/6mm-micro-dc-gear-motor-26mm-type-model-nfp-617-699-0675-standard-shaft) as a direct replacement until all-metal construction and rated load are confirmed.

A compact alternative for a benchtop steering experiment is [Pololu #2359](https://www.pololu.com/product/2359). It is 6 × 21 mm and 700:1 but uses polymer gears and a nylon D-shaft. Exclude it from the all-metal build.

## Interpreting the supplier variant

The supplier study deliberately leaves all round keep-out spaces at nominal size and treats the full 30.9 mm ZHAOWEI dimension as motor body length. For #3042 it reserves 26 mm of body and 10 mm of shaft. It preserves the original roller, interlock, coil and PCB stations. That extends the rear by 15 mm and the forward end by 8.9 mm. The new envelope is 168.9 mm long. The additional 23.9 mm is specific to these assumptions, not a minimum. The variant does not solve the right-angle transmission. A packaging study of that transmission should precede committing to either length. Both variants need a swept-path test through representative corners.
