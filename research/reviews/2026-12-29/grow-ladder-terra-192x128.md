# Salt Choir · Grow Ladder Terraces, 192×128

**78 visually rated:** 53 picks, 25 situational/parts, 0 visual holds and 0 technical holds. This is the complete Grow Ladder landscape slice of the 936-reply Terra Joinery run (December 28, 23:44 UTC), not the later 88-reply seam run. It contains 46 connector halves, 20 panel halves and 12 layer donors. No new generation or publish to a live gallery.

## What to use

- **SC-T-0031** (Bent Spillway and Boot Grate) is the strongest right-side join donor: staggered platforms, braced lower structure, exact opening at y=72–101 and sill beginning at y=102. **SC-T-0224** (Broken Drain Under Fig Roots) is the only other tested half with a continuous short landing through the next six columns (left side, same height/sill). These are different original pairs but coordinate-compatible with each other; use as a cross-family starting point and recheck beyond the tested depth, not as certified route pieces.
- **SC-T-0127/0128**: suspended trellis bridge silhouettes and visible load paths. Prefer their stairs and cross-bracing as building blocks over the densely ornamented wall fills.
- **SC-T-0283/0284**: the clearest intact/open freight-window contrast in motionless captures, with a convincingly empty black plate space. The surroundings are still separately drawn, not a preserved before/after asset.
- **SC-T-0143**, **SC-T-0166** and **SC-T-0240**: stepped metal insert, curved cistern bank and chipped dome truss. These break the repetitive rectangular wall treatment. The planting themes generally read as industrial structures and fixtures, not lush planting assets.

## Geometric evidence

All **23/23 original pairs** passed the exact 12-cell-wide end recess (all Empty) and four-row material-58 sill. **Zero of 23** original pairs passed the inland test on both ends. In the next six interior columns only **0031** and **0224** pass both 18 rows of clear headroom above the sill and uninterrupted solid floor at sill height; no navigation test or whole-room clearance claim. The other endings are mostly shallow pockets despite correct edge pixels.

**10/10 panel pairs** meet the exact named rectangle, material 28 in intact to Empty in open. Exterior occupied-mask IoU ranged 0.529–1.000; only **0209/0210** match its binary occupancy exactly, yet they differ in **21,550** exterior material cells and are visually different. **0/10** preserve the exterior material plane. Use this as a negative control for edit-consistency scoring: a correct hole and even an exact occupancy mask don't establish preserved structure/material appearance.

## Validation and decisions

Original ordered operations were restored offline with geometry left unchanged (known syntax aliases/wrapper normalization only) and then imported as exact material planes into pinned Godot 4.7 Native Classic/OpenGL Workbench on GTX 1650 SUPER. All 78 plane hashes, admitted baseline hashes, requested crops and image hashes passed, and each native result was inspected visually. This verifies the present captures, not an engine-admission claim for the original model runs. Pick means visually reusable, not an approved join or gameplay pass. **P** = pick, **S** = situational.

| Source | Result | Visual reason | Geometric evidence |
| --- | --- | --- | --- |
| SC-T-0001 | P | Shelved valve wall reads as stocked infrastructure | R y=76..105; sill 106; 12-cell port pass; next 6 fail |
| SC-T-0002 | P | Deep side cutouts and layered catwalk framing | L y=76..105; sill 106; 12-cell port pass; next 6 fail |
| SC-T-0009 | S | Repetitive valve grid, harvest rings | R y=61..96; sill 97; 12-cell port pass; next 6 fail |
| SC-T-0010 | P | Central truss bays with expressive valve flanges | L y=61..96; sill 97; 12-cell port pass; next 6 fail |
| SC-T-0017 | P | Arbor-like brace and staggered stair chamber | intact exact patch [86,56,107,77] |
| SC-T-0018 | P | Strong cutaway capsule and open central bay | opened exact patch [86,56,107,77] |
| SC-T-0031 | P | One deeper right approach; readable staggered platforms | R y=72..101; sill 102; 12-cell port pass; next 6 pass |
| SC-T-0032 | S | Sparse stair/wall motif; left approach stops at infill | L y=72..101; sill 102; 12-cell port pass; next 6 fail |
| SC-T-0039 | P | Bold X-braced spillway gantry | intact exact patch [86,56,107,77] |
| SC-T-0040 | P | Visible red braces and clean central opening | opened exact patch [86,56,107,77] |
| SC-T-0047 | S | Compact stepped machinery insert, not room-scale | n/a |
| SC-T-0048 | S | Blue inset insert for layering | n/a |
| SC-T-0053 | S | Heavy vertical mullions, interior too dense | R y=50..93; sill 94; 12-cell port pass; next 6 fail |
| SC-T-0054 | P | Asymmetric steps and strong left return | L y=50..93; sill 94; 12-cell port pass; next 6 fail |
| SC-T-0061 | P | Reusable mullion window bank and graded supports | R y=73..102; sill 103; 12-cell port pass; next 6 fail |
| SC-T-0062 | S | Busy repeated modules; harvest window panels | L y=73..102; sill 103; 12-cell port pass; next 6 fail |
| SC-T-0069 | S | Isolated root pump silhouette | n/a |
| SC-T-0070 | P | Strong rounded vessel profile and pipe curl | n/a |
| SC-T-0075 | S | Dense repeated shelving | R y=64..99; sill 100; 12-cell port pass; next 6 fail |
| SC-T-0076 | P | Attractive terraced bench underslung on real columns | L y=64..99; sill 100; 12-cell port pass; next 6 fail |
| SC-T-0083 | P | Orange bent service arm anchors a readable section | R y=46..89; sill 90; 12-cell port pass; next 6 fail |
| SC-T-0084 | S | Useful glazed fan rack; little negative space | L y=46..89; sill 90; 12-cell port pass; next 6 fail |
| SC-T-0091 | P | Three shelves contrast nicely with braced right bay | intact exact patch [86,56,107,77] |
| SC-T-0092 | P | Strong empty pockets and load-bearing ladders | opened exact patch [86,56,107,77] |
| SC-T-0097 | S | Rectangular packed frame; little clear approach | R y=76..105; sill 106; 12-cell port pass; next 6 fail |
| SC-T-0098 | S | Modules work as greenhouse donor, not traversable room | L y=76..105; sill 106; 12-cell port pass; next 6 fail |
| SC-T-0105 | P | Tall equipment apertures and mitered upper corners | R y=61..96; sill 97; 12-cell port pass; next 6 fail |
| SC-T-0106 | P | Readable diagonal step with distinct right cabinet | L y=61..96; sill 97; 12-cell port pass; next 6 fail |
| SC-T-0113 | P | Worn switchboard wall capsule with legible depth | intact exact patch [86,56,107,77] |
| SC-T-0114 | P | Clean opened recess and coherent surrounding ribbed frame | opened exact patch [86,56,107,77] |
| SC-T-0127 | P | Gallery stairs and bolts read well at small scale | R y=72..101; sill 102; 12-cell port pass; next 6 fail |
| SC-T-0128 | P | Suspended trellis scaffold with varied floor breaks | L y=72..101; sill 102; 12-cell port pass; next 6 fail |
| SC-T-0135 | P | Stacked stair shelves around a braced central plate | intact exact patch [86,56,107,77] |
| SC-T-0136 | P | Open crossing of truss framing and darker recesses | opened exact patch [86,56,107,77] |
| SC-T-0143 | P | Strong slanted stair insert with crisp negative space | n/a |
| SC-T-0144 | S | Little enclosure, use as isolated high-tech module | n/a |
| SC-T-0149 | S | Repeated grilles; structural frame too busy | R y=50..93; sill 94; 12-cell port pass; next 6 fail |
| SC-T-0150 | P | Stepped freight silhouette with long mullions | L y=50..93; sill 94; 12-cell port pass; next 6 fail |
| SC-T-0157 | P | Diagonal return cut, independent tanks read clearly | R y=73..102; sill 103; 12-cell port pass; next 6 fail |
| SC-T-0158 | P | Coherent platform overlaps with upper viewport | L y=73..102; sill 103; 12-cell port pass; next 6 fail |
| SC-T-0165 | S | Roughly triangular stand-alone fixture | n/a |
| SC-T-0166 | P | Curved side rails and offset teal cistern banks | n/a |
| SC-T-0171 | S | Flat rectangular sill, useful upright sections | R y=64..99; sill 100; 12-cell port pass; next 6 fail |
| SC-T-0172 | P | Large teal tanks with coherent long lower supports | L y=64..99; sill 100; 12-cell port pass; next 6 fail |
| SC-T-0179 | P | Four capped columns and one visible instrument window | R y=46..89; sill 90; 12-cell port pass; next 6 fail |
| SC-T-0180 | S | Too many thin steps near edge, useful rails | L y=46..89; sill 90; 12-cell port pass; next 6 fail |
| SC-T-0187 | P | Open central compartment balances stair and panes | intact exact patch [86,56,107,77] |
| SC-T-0188 | P | Strong negative space with off-axis rake | opened exact patch [86,56,107,77] |
| SC-T-0193 | P | Stair-like root cavity in an otherwise stable wall | R y=76..105; sill 106; 12-cell port pass; next 6 fail |
| SC-T-0194 | S | Thin busy stair diagonal; strip for parts | L y=76..105; sill 106; 12-cell port pass; next 6 fail |
| SC-T-0201 | P | Sparse floor pits and separated columns | R y=61..96; sill 97; 12-cell port pass; next 6 fail |
| SC-T-0202 | S | Dense rails and pipe belt, not a clear bay | L y=61..96; sill 97; 12-cell port pass; next 6 fail |
| SC-T-0209 | P | Strong standalone rock apertures and bright old plate | intact exact patch [86,56,107,77] |
| SC-T-0210 | P | Crisp orange-rim empty panel, strong parts candidate | opened exact patch [86,56,107,77] |
| SC-T-0223 | S | Repetitive façade; use mullion units | R y=72..101; sill 102; 12-cell port pass; next 6 fail |
| SC-T-0224 | P | Deeper left approach, strong orange ring and teal banks | L y=72..101; sill 102; 12-cell port pass; next 6 pass |
| SC-T-0231 | P | Clear damaged outer profile with asymmetric woody tangle | intact exact patch [86,56,107,77] |
| SC-T-0232 | P | Braced steel capsule with a direct panel recess | opened exact patch [86,56,107,77] |
| SC-T-0239 | S | Fine fragmentary ladder machinery donor | n/a |
| SC-T-0240 | P | Scuffed dome truss fragment with clear bevel silhouette | n/a |
| SC-T-0245 | P | Very clean left stair and open pocket | R y=50..93; sill 94; 12-cell port pass; next 6 fail |
| SC-T-0246 | P | Strong wide glass bench with deliberately open bays | L y=50..93; sill 94; 12-cell port pass; next 6 fail |
| SC-T-0253 | S | Dense rusty filter grid, good harvest material | R y=73..102; sill 103; 12-cell port pass; next 6 fail |
| SC-T-0254 | P | Stepped lower beds with regular columns above | L y=73..102; sill 103; 12-cell port pass; next 6 fail |
| SC-T-0261 | S | Compact rack asset, repetitive slats | n/a |
| SC-T-0262 | S | Rack with left-right separation useful as parts | n/a |
| SC-T-0267 | P | Bold repeated pillar section and visible stepped threshold | R y=64..99; sill 100; 12-cell port pass; next 6 fail |
| SC-T-0268 | P | Framed freight cells with enough individual variation | L y=64..99; sill 100; 12-cell port pass; next 6 fail |
| SC-T-0275 | P | Glazed mint wet room bank and right contour | R y=46..89; sill 90; 12-cell port pass; next 6 fail |
| SC-T-0276 | P | Shadowy console room and shaped left sill | L y=46..89; sill 90; 12-cell port pass; next 6 fail |
| SC-T-0283 | P | Best close visual intact member; coherent panel grid | intact exact patch [86,56,107,77] |
| SC-T-0284 | P | Convincing open member, darkest central break reads well | opened exact patch [86,56,107,77] |
| SC-T-0289 | S | Heavy desaturated backing swallows small details | R y=76..105; sill 106; 12-cell port pass; next 6 fail |
| SC-T-0290 | P | Twin tiered rooms and understated mint highlights | L y=76..105; sill 106; 12-cell port pass; next 6 fail |
| SC-T-0297 | P | Angled structural truss with useful valve frieze | R y=61..96; sill 97; 12-cell port pass; next 6 fail |
| SC-T-0298 | S | Clean sparse utility wall but shallow edge | L y=61..96; sill 97; 12-cell port pass; next 6 fail |
| SC-T-0305 | P | Rust crowned vessel and strong opposed diagonal braces | intact exact patch [86,56,107,77] |
| SC-T-0306 | P | Stripped hard steps and strong central square opening | opened exact patch [86,56,107,77] |

## Source and capture fingerprints

Each row links the exact original reply, restored plane, and native PNG by SHA-256. Source queue run: `salt-choir-terra-joinery-20261228-2344/terra`. No raw payloads or assets are included.

| Source | Reply SHA-256 | Plane SHA-256 | Native capture SHA-256 |
| --- | --- | --- | --- |
| SC-T-0001 | `454e07a394b10c000eac03ec6b8530b433162bd6b95b9163b648b51985adf33b` | `f8a160288f5d276c71801d01a7c8a53e14d27a7e3f798c55b28db53d511ea1f3` | `cb9d1466f51464f9dfa74ca6b9d32bcac7821025fc3a5dd176d4aab6d44c5c5c` |
| SC-T-0002 | `663d83a9780c78c155ff759848a18822336dd51a0f13146a793f296dbbc156b9` | `41b9872db9ee5a0b8fd5657b99e132a39b33acac5413fdde5a61e48e37337eb9` | `60a48fa8d2d2d7f7fbea2e56f65c743a2dc061c1744e047e7d88e7321cea6759` |
| SC-T-0009 | `b648547aee77b08ae571567428589240217735862b38b92973ae28a665878368` | `5771dc785dd864415df55c2f8788b95f0463cd3079c8ee7163fa30d486a7afeb` | `bfd14504ff6153aad64149ff1d12e623c93819dec9d5b12978327d78b7a276fb` |
| SC-T-0010 | `e2c714464b25791a0130d6cfadd742a58706283ee78d2c414cd6a9a7b4232b99` | `625df770909f603f116a9789ad231f4c9a117c822474b5ae06be0251190cf34e` | `1d6332edb40310c27a1fb130c4ffabd04df4e28bc72f546d7a7b16562c32e10c` |
| SC-T-0017 | `c72408651ba5ad88ae8d1bd2eddd5639446390bcc326c6df531147ebfb0a3c80` | `460761e1f2bc3c452b5b082622e1ef8ad1427ab75963d18e8025a17502083af8` | `a929099f0ea195a82a37fbf82fddd3e8fa71e6edd75d58a50f3189d0279929bc` |
| SC-T-0018 | `f3a700556d22013ec903de988db3e4ba764fd3af1a26d4f2edb0d23c56d4f128` | `a93f099083d0d0208e772d019dc091e6a7c40a35daf1eaab9401c0141cbcd499` | `30f17e47ec506f8d440dffb6a15b7decc9337eb8b772447d753315beb94f2653` |
| SC-T-0031 | `734dde34ec09a1a0b1a8a45d59ff124436b32ee1caf48b9034cc805126e044da` | `62d4af487419a7ea4532b510380e8b99b41f77bb38561cf5d63eda0aebf7db9b` | `83e42f3c0f74c3a15e2cdcdd4911370286fece8457e33c611bcabba0632382a7` |
| SC-T-0032 | `447cdafed3066ce9e68e9b9cc3125108efb88c5970d1f25fa6b6f0e1d8461811` | `8d76daf24b96d4d62b4ddefa0e2b144d656581996e8e5948b25feb895d642c4d` | `dae8d329956c3c638a216719b3dc8b0a57dfebea7beb45a74f44be5779b72640` |
| SC-T-0039 | `861281997d9df612ad28aab388b37216b9eefed6868b0ed7147efc518b043fb3` | `efa1db4821ad1e4687c74231fa4a4110588ce87e10b445cc399edf9cdc9c0c16` | `9d8fc8d5e4d111d226551b0cff778c4ddce7b0ed1b39e92bf5592c14920f9cd7` |
| SC-T-0040 | `e4b00d80e42f9d3f2b7e70fdedfd7e334ab4910c3c75f776beb60c4e62b32a04` | `55ad15e8674de68e32705d068893bc8896b114ff254961e2633bbd271d9148cb` | `2540a7f0df1be76c3c28e299eda89ec0d5aac9ebb47d64b636806c157511cece` |
| SC-T-0047 | `41b7ee85c14676317ac2cb486653c8ab6f5d86e48fcdef3cf1a0a0019d612763` | `bdae9b96e34725b890daa1679864882fa32018f733d2ee12381eb67bbd081c3f` | `f355d28f4f6a2de86c31e49865d690c9a62bce5b8a85517a452cdf04a76ba976` |
| SC-T-0048 | `fa7ad1403a23248dab5da14ded585aec2e94e8864d0e475f492e20900a10e933` | `b93f687c8e90d9a5ed65cef3f12a8d88c68e0f5fa5e0519347766b0028b1704e` | `5e918ffef647a41ae1002051dcb9c8c37b1000e704933dc56bfbe2183f956830` |
| SC-T-0053 | `cfc22e46f2058d601d2f1e9fd589c541ca4892e5c62916506df1a614be8e31e9` | `d115777dc4ff86352c35b5db5cd263fb9a0e637fe104e33b3cd9987919672972` | `ec9d81d145d05b324a885f63b0d11406653258188ac423dc09f45a74025651fb` |
| SC-T-0054 | `feff24587838ea0c82c900b1f6f5c26174d4a0fdb5024761a3dd7c7c459eb5d6` | `9f4071be19e1496d4850bf1594290409165ef8880b9c847faa3b3035b99501ad` | `b430522f21110a818e245f886605645e501b9cbcfa751f5d35930eabff6c69ab` |
| SC-T-0061 | `38f56f028b3b047b35b2d166e20d03480913f463f75c544d6734afe4499b0a8c` | `17edd61fc9ed5aa463825f346e72802405250122da61386ee370ce3328bf46a8` | `04c249729f981c48142b87c31d11f95eef8f559a2210f3a8cbac8d036fd4b97f` |
| SC-T-0062 | `2ba8e2210bba1f22b5ff5228769ced9d6a6ca8daa3f9ee7af7de59c4519f2bbe` | `a8a1dcda830f90a3675c9c3ab8ebddd264dacc0b573ddb8e19d98269d61fb53b` | `eb53f9dc26138270ce5a0ee9b9d9ef48a9b7037290df4f56751d3ee89a7a35bb` |
| SC-T-0069 | `ad1bce1fe7c29d01592a82f489d7560b7117c4108c03e991e4eede739ef09765` | `ade95e3a0453d99febbaa953be7c57b6475b9b01faf93fd998ee1653cc500a27` | `c460dedc4c6aa30c1708630fa24905ead4b5e4807e09b3803081977aa2053c38` |
| SC-T-0070 | `a64bde9606215b5c8432b8d7d64e2fe48421e879048ea3f21b61d0147e789c08` | `20b570719f45a98420faee3ab78394adc1e735f4d04f1f389291ce81b31183c3` | `7c575d2184ba242486d48dd352bc7420398f72684cb777bb9592fa6debbfc7ef` |
| SC-T-0075 | `d671c35860e959c63c6af6f2f354cbc7b0b555ef90718ea90fc6d5b43d93bd31` | `d3de2c65b2677273d2893ce6e4ecaa34b812b926f9d843dd1664b863855e16be` | `a2c02436b32b04bdf55656ffbc037b9409b70abd6a3158d6c07a3d6dbf341f4b` |
| SC-T-0076 | `0615f9b11ef601a1012a8bba4e269605d2ebdc380e533f9cebce4629d8bd85a7` | `5e929175c50766e3a502d1f7db2ec472247775b7863e2c01205fad5c6e48e3d3` | `242310f98361a3140a271cd79352af5b054904e0b88099dacfeecf6e543febd2` |
| SC-T-0083 | `0b3eac14a7e8691480544433ff0d194befae7ec4f1b0c105ec908cb9aaf0fd05` | `ad2319b39e368d359fea05200dcb580de5bce8c043e3e6f5c77a0bf51341b455` | `2de26a23c9bbe8769789c2ae550bfe84a25123c05c5e96c33858b629875b7394` |
| SC-T-0084 | `aadd44c606ebaade8afb42f3b9f2b9e02601b26ae8962fe4c189c746fe19dd90` | `a8c003c29bc8b9eea4089e0d4c908b0417591ac3fc3f3868bd9096c1fd3c3709` | `d27898f1a8855856b3f6f8c499f11f4fb470468626cb0a7b221456489081b978` |
| SC-T-0091 | `62b08c7a24059e07c43aafc71ce11109659c0a037b2da80eb378bf99f8a8e944` | `bf479572c78ec0618316c535ce9e77b580e5299dcb3e507034b8d36a97493536` | `b507bd6eed0e0a354a7ba9f6d46cbe9f0398f915117cb9c852b44a8fda0b2d30` |
| SC-T-0092 | `09586ca297c69d61f1922dff2490fa5976633ae103ca5425d3ddbc3ed4170f61` | `18c263290015fa54878e111a0c9e7cb842a2c118440e901cc767fcc97f45b994` | `456911dcef0a733a1c47300f636d1403973500a919842dff564b017b5ff78e7c` |
| SC-T-0097 | `f578a3d8e747fc34eeef7071bec076e3e9166d7b5e5183dabba80a78ea48776e` | `835fa2e3e6b30d5db45b574bdc238c5ec9eb737be5a6ca7467902fdda57b12ec` | `362ce3c5117f0439321183f7ed684b664e63dc8be6a74b52e487c4f01bda14fd` |
| SC-T-0098 | `66a193e07ab10d179fa76b03601f0deef487c064ba384362525c0c3968f6d000` | `10aca9bdda26fe45194f9f67d12d14d5b25b5b687083ae705da306baea5547d4` | `093864610ce6229d3c394b290adf5ed36b2f20a92f304d047e163c20031f97c0` |
| SC-T-0105 | `773f4e474a5ea1c4f97bb6b7941ffe094c14044611c18abc71d49c8a1e1a0b69` | `9d0c5b9341ad6f251163ac63c7460b1707d90f76799cf26b5bdc341ca83a2980` | `5c7a3d39a60664e5e537e2b6aa44463bc68d7c61a17f4a4f96b27db3a14bd23a` |
| SC-T-0106 | `eee55dca03adf104ec6dd307f54b852529c188f1b408b59f266e2541fa366a46` | `e21847eceb28b18afb0947d8cfca647763e6170f7de1adef3b1d63a1be8d1232` | `480dc054a34d853c3e9beccde1745d79e0e4b384280c2589fb54d8eb85bd83a6` |
| SC-T-0113 | `3f7b0b299e5ba242c5b587693cda711959f4cdb2c2a69c2b85e13b73879cf09b` | `cb07bc66f181813291ce8a5281d556e2bd3bf464256b8b36a5ef67304437b530` | `91df55a2b9e44316b8232133839fbdded3b0491466417719896cebb24b555a3c` |
| SC-T-0114 | `fc8dd2e530c9b4e6576d9d932e8d9974b2126793ba703d7169be199c19024d03` | `1d5cee74c9d9af58c07b57e8bd97d3e91161f716488fc35ab1546ada878db7d0` | `3e8dbaddd480c39d1ccb2e7fe918285f0fc0acdda79f93145c12827fa3040a40` |
| SC-T-0127 | `32c3c58206507575fd95e52c4c3ab40322132a30f9ad85498d35a56cb33413c4` | `1167d70f461036004b558f1bf4a4b5e1753f29c539c78534417bfaf9dd801f99` | `5fcb7696d93f8a9ad33993c86a5e3ba19c8270a1df78730114568b7d59cd714b` |
| SC-T-0128 | `5b0b1d1a8feadb8e72b75522ac86938d247e5a1e5650786ba61c85a00177635f` | `fa8a99dbf85e9dc66b4228c6fc7a9257a5f3ddf6edc3f838333a6f47aa1f8f78` | `611ab9bff020e143a343f261e4e6e342c06e7160c928f1c8b11b1cfc41a38df5` |
| SC-T-0135 | `14db560b19861ce9e1672c70a838c590df35f71ce03b4da19f5aed0b133bdb1e` | `ed0a0f34f087cdc51883d6a5bd3be44ac9a19ab3e4df1e5ee5487e43c7b0f972` | `1c5ab840502c00d325e7af0d444c7dede2f620bf9d14bae2ff563fef2b487616` |
| SC-T-0136 | `0f1803a59726fa9f06c6c914c4c5b126327281aa97841d7c92e5f64d24bbb5ea` | `1b64970c928980d536c215ba50a388a18673613edb47015252cda01ef6bb4a36` | `3ac5f3671e347d6985dc7333a0305bb0887103a4ecbae4bc5d3c81f7cdc74058` |
| SC-T-0143 | `50ebd9dd267d99701e6362d27a0b125e676f1d9436fa586300cf1ada10d56647` | `6eedf80c74066bdbd60c69f6d6a4b0a93e2c7528c1254ce743e061b6e0f584f7` | `48a4fd15b1c19a71eaa0ddfb5c19297d262914022a4cafc809c866e6a9f7b522` |
| SC-T-0144 | `5ad2e30e096bc40e106470e4ceacecd1c3ba79d834350c6e8044bbf799f92cca` | `9fa673df85f0ff74f8f286669b67304a707536628b4cd43cabe25a781b3b66e8` | `63d25ee3d2bfa5b394f7211ba36faec3ded02fa3acbe161d61127154cf4399fc` |
| SC-T-0149 | `84f0cb86c2679e676c4d0b437e16bf127f321fc9f0731ef76927e8eb361f505f` | `8194b02eb90b2af022962c4a5cf59a8fcabf5b8fe8f9f208817914979966dd39` | `10c779b8031cf8f4c0fd361cdaef8eca53e661eaab026aeb1660c6f80c341077` |
| SC-T-0150 | `56e334756d607bc1313abb9c3eeaea02b1891124bdd8bbc6d9826e2496a0ae74` | `0270effc38720b476fedd6738945f5b2976f646f6f727177c09b8b7bd1b87ca0` | `c9007bdfa66a1525d732729bef0ef5174c2f502aac01d3ae16c347e0c1e23b82` |
| SC-T-0157 | `c6d3cce6bbeace192b8d74c9567946dfc000a0f686833c42260ac0a8ac1f7a4c` | `ce42d084ab87db80571612957923debbff067f7ba166522e6ecc61987dcafa06` | `19e4b9c7e26d56d5ac5e8b9a11ed3fbb165e154d07981c5084a17eab55d6ace8` |
| SC-T-0158 | `09c97da9fdcfacfa7c15e077cfb676e955efe4cf0afaefbda64f3dcc2efb69a3` | `3fe2107030b7692e8a7c57029da2fbbcd7c2bd49bf9361af42c541f8e5999fec` | `058c48e26c59326e6a84c9e9d62a2d2c006af36019f1f31afc97b49b5bec390d` |
| SC-T-0165 | `de080b7f84528da490528ebb4247914079619e6f1235ae165009ef29c8e26a2b` | `598ab2a778de14c7ff3dad48802e67379311ec2985619de46193d4cd5c764e4c` | `59630ff912d32cf1396d6a5b8fc6d64fa541610eb64ae27bd5b253cced0154be` |
| SC-T-0166 | `6c2d930081cc96abd41f30285f079dc2485c07bec433ffcf4b1c1b481abbf5e8` | `07b935b5ada9bd5b646809eac242280b048790ad9ff859320673a1f661d970ad` | `110feddeb58150e004200498cd8a0aac3e537913992def05847c5dee17945cb0` |
| SC-T-0171 | `30f973f2e66a1086d2afa1aa9be113b7c45017fec36e1d5864c0c3cc55532f05` | `7a0b6033a9fc44eee8ef6470603e4f733efb0eb91069729bb35f3f12b39c0b16` | `62bf69ce750458b35cd650543bbea8c7296e17884e4a5cba25881ffd9627725f` |
| SC-T-0172 | `2ab178587979fd82591a562401a4ab2224669f912bc26d8bb9644a7ee8a5ee3d` | `93c6b5e8e78e961a1f451abffd51096952459b0e6339ab051ba424585c575b39` | `388bd574af7ead3764133982ca11b4d39baebae98ee5fc106505108e9730ecff` |
| SC-T-0179 | `5ffefff7bf8e04d6464c03b7275e3c3d3967933ab9e34cc5750618b00b9a3f9c` | `e8ef962e7fca09081e919c734679f462a72d6785f8374466f7a7105b24eceafa` | `af4b4d4dd56d926e763609c1d2b552d792d55e250c6d95f1160e5b04561a9c2b` |
| SC-T-0180 | `1a24c418e1d9d184917897218ffdef11b1fe747ae7329abfadb2be0f1287c9cd` | `6f4076c225cf5a84bbf79a102a65abb547cf5af0ae937981c4b469df044edfdc` | `f3a83877ac44c2dda52a279314b951d8fdba96b04686aaa051f7c233fac10cc3` |
| SC-T-0187 | `6e223a85ccd1cdc325fc339ea09931cf3683e476abe8111af1219e0984afa269` | `481e96546bcf93dd8171fac98ff4d5786bcfacc1197186bf68e9aec1dbc18c26` | `64eaa33948ef2b1426263bba92d55f3428b9fb0cfb9fa819413c85de461ac8f3` |
| SC-T-0188 | `7a0a2e701421101a876c0c7605f1a0c9ec3b681c3603e7bbb734add5155c8bb9` | `5fb85498b24fe41e24c0b9c4fbc0386694802270230ffa9af23dd21f65086d02` | `ad07b54e44efe565433d4ecbee74965bbe1c72683899795e56f844fa2ab99267` |
| SC-T-0193 | `3c11344dd7d91af0f9bd74f732ef208b2fdcb6872eb6267ee8f23a55d1f29e02` | `fd6dbf0fd35d9952c66c0ea63eedac1bb09b1a560a48b6289bacccc232e4fa6e` | `bb96a57bbc798514e23a4adabd2b165a7eefa9738b4e3e83c9073f681244ff84` |
| SC-T-0194 | `02855431b17bb1e7c551c6ebc51d7e0872398572102c1c463656712e841f5442` | `ff6174833287480dd7ff8aa5e32ee898d3f7e1e96ae2c14acc0a63f69de550bd` | `5516e4da91eff5b456de75bfac89b3c6c3c51a4265372b99b9f58bafada7e225` |
| SC-T-0201 | `0faa07d43cbf5e87119c715b01d28042746a7565df4fbe23b7e6838df0810a24` | `770a693273bd707c70150b1918466037cd87c4bd38a1320b1ee84526e5e9ae55` | `e7d84277f32c64420576e3ce37ff4a90f767c32ed05a6f603fc45779f5eeee94` |
| SC-T-0202 | `f6b38ef8a6ef27f324dd2430f78fcffa1e7bc75f7ef10b73ffd10665ac4556de` | `e2573b0fa405933a2d4a316e44357b5949e9824ab12e91001fe47b40d6aeec0e` | `6a81d39dddfe445f76d729e5cb1396e4eba842feabcb649ac39fd955ddecf0d6` |
| SC-T-0209 | `abe539b2ef86c65fcf147cc80542babe24bbd73843d40b0895fa248ccbf6f407` | `763b96f371901db4482a35ccadc69c0cfeb309b3eb60b02848d86b812eff5eff` | `dd69c869d40184e4aaf8079990095212c54b4431addebaa1ddff925c0e7af775` |
| SC-T-0210 | `5b542c8f52fb79f5ea0cca99e76db7951c4c4050ed5c44f04acb785c504ebc5e` | `95dd0fa50840b0dfb004d43b5c486c92b27742c96396b6a4bafbe4be9dd9a0f3` | `d68ff18d31fc60ec72e19e22c8165c3561c643f91d0e8b09cc74cad04651f8d0` |
| SC-T-0223 | `8ae4a09f838f0dee529f7a9cfc2f8d59a24a9958dfef048f1d0b6c5c5c812232` | `6bca102d609336cc884079de121ff2d35b151cc4f1f4cbf3c7f752bb28147f14` | `124968a59f8ff6a9f619645c9588afb4f0368ea590b151c9af7d90d55d2b0ada` |
| SC-T-0224 | `b195a1e77225a15585a6c2a55affeba5bcb517fc7329160a84fc31f10234742f` | `694f2d36f692a9706e55b4c24e018db5ac1971bfb420b6eb1b293ffc54672e0e` | `ff603818bf3d5763c9bb72523b936763cb4f9154de02b2dacfb044dff46a1767` |
| SC-T-0231 | `319e5687f5d860d73a6771ac67b51233a5c3debe8499fa7f827ff514c9fad0dc` | `c2c071ba5ec26e1d6256bd89522d6b01f4df34bd00402cdf22597553572755b3` | `9c6d074f114b272838420a77e529e1dc69c3e135a1a6154349d09bb946b02b7f` |
| SC-T-0232 | `36737c039f38507e44da92356fa2c017413b6fad345ce4583f038552aa75c40d` | `205d259af7717c2fb65415e71baf8e41b4e7c0f35797ffc11c29ce6e3d7a2b7b` | `5fb5639466bd2a4a03213fd08bf251d1dc8eeb5cfa1c1b468557c7adb4716766` |
| SC-T-0239 | `e5090e405d221286ae48721fef2577516f288cfcf1e82dab94b09069ec199382` | `f913bf50fa95ea8eb766eb9b06a7d7f28b25e672e4e973669316a45e14339983` | `a1c0cbd545e2633fbb4c0b78b2dea95b973aa23b639e467ad75cdd6c3adb44cf` |
| SC-T-0240 | `6e19180e6e0513327e770fabc75922e6a0b566e28d0854ae1e38585dbda00639` | `43410ae4dc9a1f1f5d1266cb9a36fece918398d1c77be3d7b5834a5c27f2ff35` | `84df4ab22bb3559c0ad2e71180d7764bba451abb125ea8256638bb3f03469897` |
| SC-T-0245 | `8a36fbd91a81036eee1d7e699f73ed119d7b9105f3d83d68f12c002da35ff5d5` | `b4f038be6a6ead04e578d90fbc3289060e1436dc27821cc456192708f0436ade` | `1c090329595a5f2ef91a70b973444c376a7566f00bbbe1334b5d8cf50e22f7b0` |
| SC-T-0246 | `77d301d68290781fa763446460fa26e25b49c5817ebc581d7767c683368d0489` | `94c10077782c3acd6ddd0d360fafd8d8bc667f9fbf8002f8051535e61f27da2a` | `09d95508c2d6dbb96508a42cfe1b0de4cb108ddf6d787bb9738c4421c08267eb` |
| SC-T-0253 | `e41783a8103925d059715080882e0af85f16e07e5166eae0421963e5440df253` | `4396dbb1546a84de6ab25439adc5b4fdc1e63b5bc048febebced267455dbefb3` | `b96b883bc87d90da296b80f0853f3ea8dca414902811cb2bbfdb31959905346a` |
| SC-T-0254 | `05401264cc6a9c3b610595bfb3ec8d6739b917ef7bebee641cc1cf4e5690ef93` | `098b3e815570d3a76b3b06d008ef1ef11a591e1b115ab8a94d1eeb20d8ca0dae` | `a2ae445402a23e664380d458333f5ceb81f193fc9f8a2e7748acd1a60aad88a0` |
| SC-T-0261 | `10fe3ea7423b5133f537aeeabda350a96170e926ba08d55ea68f20a87d08ed2c` | `51d08df0145c1d8d6b59d1275cf7264b88b827987018b917e33f2b8fb73960a9` | `f054f97411cf9d965e05174a42e73bdde710a3fabdef38a0d36556999e9e3fe1` |
| SC-T-0262 | `b24959c8a5b4c5ddd1392fe46673282f24f245e59c3a47eb916caea432b5a65e` | `09460a5f7cb317def2b0e84c36dcf5963fd8f6396ec21fdcdc6b07a0f3ff43a4` | `3ee8018aa421ca8571459fcf4794ac1bd1a08cd9d159778543dfed8dfbb7f0ea` |
| SC-T-0267 | `eee1d06feacd6a34d8313f13bcfccc030099da3c1af376fe7aad1537e1a0ef36` | `1a0f9112f5aacc59658cdabfbbe87293d809ff4ffd00ed0bfd897c0e67296018` | `099b5ad2dd7eb3c9aa67327c68a3cb546aa019d235d8bf4bf01d7fd1acb9385e` |
| SC-T-0268 | `257d3861fc3684d5537eea190e5b136d7882526f3acf5ff44acd063bb0105507` | `1133b09178fe15db846ff0e38bcd06a226b26cbddd7ae25af44ac7e5adae4822` | `e7bf4808cdf5228b11cda7c225205fee7ab8646b261799d78c27ea764bea78ff` |
| SC-T-0275 | `7dce4ad3eb7b3a02a904d3938411acbb23a3a882d17c4d7e231107b05ef42f3f` | `aa1a06226d8ce406bd69e4510a73426a98127d3c94697295c64e38c9129d0d85` | `83141d012aa8c6ffa226580ac1ff606d6a8edc2b085bd2cfa7245eb76d140156` |
| SC-T-0276 | `d46c7b8c95f64174460508fe324f32e12fdfb0a93a7e6e9aada61a1ba4922a32` | `235e58e5e3ca5d95afb97d8e0c3784066fef899ed56aea5c6e229de8af9f1860` | `2c3a9870eeedd552f84cb78c334b15409a5684e64fffa87d9843dfcbf91f8d10` |
| SC-T-0283 | `55dabc7ea9c5fe5c9b8862219741fc5d9bb8977cc6b06da4450d7beeeed3d516` | `785aad6246a829160e9284dfde5c9e1abd13feb36b29dadafe3276d1ea9921fd` | `d29da6459a4a6e3341963ca1bccf684bd4a9c8876295f01fd42a1614b6a5f594` |
| SC-T-0284 | `bad677341db765951c0335b345e01355ff90ced0bd05932369eb6cec8d40ff15` | `e2ab5cf125f8da29356d30429b01ec6a7d15818a40360f8194a923deb0542c99` | `ef60721a991bf1843086d9bff186279a9fea77e5636202f536138310b5947937` |
| SC-T-0289 | `38d29788fb1fb8ae31abb6f12047347694b7077318bdd681273151e7e880e640` | `b4b9d1fbf7f36ff998a101fc32072bd1024d0004c2a3d169eb9e427d14f39315` | `6b7c6eedb520b028f6b64ab8b8865067579782727b59cf537ffd4e50197e6abb` |
| SC-T-0290 | `ac894bd8ed6f893dcd56cfabaac9066bb07fd2d41ab2a72575e2cf731af4cb16` | `9c5c77b17962e687e5f34def2467a17dc1e0b81ee48d0914b231225903c5c340` | `cc6bd61d1d08a6c3157353cdc2a08f8f6635ec7948dea1c41906a1b03ed66f18` |
| SC-T-0297 | `b161524830117fea8ae608634dcc7a15e685d558d17e2176fa7299d358f362f1` | `dd256467dde3660530fd3cc60b13f2e78e0cdc8d7f1b2a2e8d7593846f670368` | `d16d6d45f071e4299557867981a29ff9bb4ef6929506459b0e3efcf736e64fa9` |
| SC-T-0298 | `c6e095b60d9bf41262961bc1cb1d5b4d7139d409547b7601304d9095a5f6d158` | `c64c1c4dfde5f83c694169c5b481c6518d0e7350c986cf3bbc7be0fa7465434c` | `a971dac3388c4142c89122b6070bcba9c2efa24d03fa2c1dca65bbdc3fa09325` |
| SC-T-0305 | `4ed539778e112df1997fdb12cdbd816f2f2f1c85d2ef9bddf7f90651102053ec` | `587878109c3e63a45ffaeb3141cb23f600092d4691ea08523663c9d923593ad4` | `07bcf57eb7205aaaf19555961b1f711c5eb1971b3bca1fb1a097ef00d8869f53` |
| SC-T-0306 | `2ce789c8a858b4c4de28790ff66e61ff6501c9c14d1e37db0ac5da9865f255da` | `443de1f003d7cf30dabaac475f2553a7b9365b4687e0337844dd2858720f832f` | `1fc907c567cc83bee0d205d8ceddf7b7b651644c3fd1333d307eecd6b21bc91e` |
