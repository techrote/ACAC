# Sediment Vault Gallery

An editable, two-way Play-layer extension west of the Suture approach. It connects the existing incline to the Vault threshold over a structural gallery, with two grades down into a glazed observation bay above the old machinery. The shallow runoff collects in the lower bay during the tested walk; the gallery remains a continuous footing route. Existing city artwork, six actors, and the eastern Drifter geometry are retained. Only Acrobat placement changes for this variant.

## Rebuild and play

1. Use the same archived 8192×512 Wide City fixture as Suture Service Deck and the preceding Foundry Air Return. Generate the latter's combined service recipe first. The expected parent Play hash is 44fbb027a382e21054f1c40f97ae095fe2faee52332c0c983ee6fba06cfc446f.
2. Run python make.py ARCHIVED_PLAY_U16 AIR_RETURN_RECIPE OUTPUT_VAULT_JSON. The writer checks the base and parent hashes and adds 4,358 changed material cells; it does not alter either input. Expected candidate Play hash: 89e183b81419d7fd24c2881cfed1cd80d4aad643da641aeada8b3e0354245726.
3. Run roundtrip.gd as the archived Workbench scene-tree script, in an isolated profile. CLASP_WIDE_DATA points to the original fixture directory, SUTURE_DECK_RECIPE to the generated recipe, and CLASP_WIDE_PROOF to a fresh output directory. Set SUTURE_DECK_VARIANT=1. For a normal graphical run use CLASP_RENDER=1 and CLASP_WIDE_CANDIDATE=1. For manual play use SUTURE_MANUAL=1; click the world, move left with A or Left Arrow, cross the low bay and return with D or Right Arrow. The camera follows Acrobat.
4. The test uses standard Workbench movement, turns on grounded x4630, and finishes grounded at x5200. Evidence records all eight marks each way. No jump, boost, relocation after spawn, physics changes or human play claim. Does not address the separate westbound floor invalidation reported farther east in Foundry.
