# Paired Bedrock and WebGL studies

## Coverage

The first camera study covered [32 effects](bedrock-samples.md). Another 60 approved, single-cast effects were recorded on Windows release 1.26.71.1. There was at least one matching visible timestamp for 55. The remaining five (slush_reap, carrot_crunch, rescue_gust, gale_horn and thorn_return) need another capture before attribution. Older [billboard observations](bedrock-billboards.md#observations) cover 15 more effects. All these observations remain **partial**.

Each row below links to a processed pair and its machine-readable measurements. Bedrock appears on the left. WebGL appears on the right. The images show absolute changes from the background. A tutorial-overlay mask applies to both. The area, centroid, bounding box, principal axis modulo 180° and mean RGB of changed pixels are measured before resizing. Each channel threshold is 5 and a detection requires five pixels. Select the time maximizing the smaller visible pixel count in the pair. Review all four times for motion, first and last visibility. Brightness, random streams, lighting, camera field of view and wall-clock latency can differ. These samples cannot pin down exact lifetimes. Large offsets in fast attacks such as cinder_riposte deserve closer inspection.

## Repeat a study

Use a disposable isolated Bedrock test world. The chamber script changes game rules, camera, time, blocks and player position in that world. Keep it separate from existing worlds. Install the same Python, Node and Chromium dependencies as the [capture tools](../README.md#capture-a-webgl-preview).

1. From the repository root run `python skills/minecraft-particle/tools/bedrock_lab.py prepare gale_cut frost_shatter --out out/study`. Omit names for unmeasured eligible effects. Set `--limit 300` to increase the batch. Live targets, event chains, multiple bursts, large effects and non-default variables require separate fixtures.
2. Put the **contents** of world-files into the new test world before launching. Open the lab with Bedrock MCP and wait for the dark room. Use the actual isolated instance number below.
3. Run `python skills/minecraft-particle/tools/bedrock_lab.py collect --instance 4 --out out/study`. The localhost MCP relay must be available on port 18081. Only the capture commands and screenshots are automated. Completed IDs are skipped on resume. At 15 ticks after the cast command, one emitter starts at the recipe offset. Camera angles are both 24°. Web replay uses the recorded timestamps, actual capture dimensions, seed 42 and 60 fps.
4. Run `python skills/minecraft-particle/tools/bedrock_lab.py compare --out out/study`. Inspect pairs and the JSON under study/VERSION before publishing. Keep raw screenshots private. Transfer reviewed pairs and metrics to the skill studies directory and add the matching revisions, version, evidence and `paired` flag to observations.json. Keep historical versions. A recipe change invalidates the badge until it is retested.
5. After renderer changes run `python skills/minecraft-particle/tools/bedrock_lab.py regress --baseline skills/minecraft-particle/studies/1.26.71.1 --out out/regression`. This comparison needs no running game. It checks WebGL against the recorded web side. Visibility changes, center shifts over 3 px, extent differences over 6 px, color distances over 12, axis changes over 12° or area changes over both 12 px and 15% give a nonzero exit and a timed review list in regressions.json.

## Captured pairs

| Effect | Time (s) | Evidence |
| --- | ---: | --- |
| acid_bite | 0.585 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/acid_bite.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/acid_bite.json) |
| aegis_echo | 0.63 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/aegis_echo.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/aegis_echo.json) |
| assassin_drop | 0.48 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/assassin_drop.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/assassin_drop.json) |
| bitter_sip | 0.491 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/bitter_sip.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/bitter_sip.json) |
| bloom_step | 0.607 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/bloom_step.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/bloom_step.json) |
| boot_polish | 0.157 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/boot_polish.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/boot_polish.json) |
| brittle_vial | 0.151 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/brittle_vial.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/brittle_vial.json) |
| broadhead_cut | 0.501 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/broadhead_cut.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/broadhead_cut.json) |
| catch_gravel | 0.888 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/catch_gravel.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/catch_gravel.json) |
| cinder_riposte | 0.483 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/cinder_riposte.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/cinder_riposte.json) |
| cloak_runoff | 0.519 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/cloak_runoff.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/cloak_runoff.json) |
| crush_bolt | 0.15 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/crush_bolt.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/crush_bolt.json) |
| damp_wick_hit | 0.173 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/damp_wick_hit.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/damp_wick_hit.json) |
| dazed_spirals | 0.626 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/dazed_spirals.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/dazed_spirals.json) |
| drake_chop | 0.152 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/drake_chop.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/drake_chop.json) |
| droopy_gloom | 0.821 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/droopy_gloom.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/droopy_gloom.json) |
| drop_test | 0.974 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/drop_test.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/drop_test.json) |
| drum_fault | 0.571 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/drum_fault.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/drum_fault.json) |
| dry_throat | 1.191 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/dry_throat.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/dry_throat.json) |
| dual_capacitor | 0.844 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/dual_capacitor.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/dual_capacitor.json) |
| effect_instant_damage | 0.524 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/effect_instant_damage.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/effect_instant_damage.json) |
| emote_alert | 0.15 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/emote_alert.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/emote_alert.json) |
| emote_daze | 0.491 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/emote_daze.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/emote_daze.json) |
| emote_hungry | 0.492 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/emote_hungry.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/emote_hungry.json) |
| emote_temper | 0.152 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/emote_temper.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/emote_temper.json) |
| emote_tune | 0.82 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/emote_tune.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/emote_tune.json) |
| fern_walk | 0.515 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/fern_walk.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/fern_walk.json) |
| final_chord | 0.82 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/final_chord.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/final_chord.json) |
| fleece_clip | 0.155 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/fleece_clip.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/fleece_clip.json) |
| forced_calm | 0.821 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/forced_calm.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/forced_calm.json) |
| frost_notch | 0.151 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/frost_notch.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/frost_notch.json) |
| frost_shatter | 0.21 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/frost_shatter.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/frost_shatter.json) |
| glass_ripple | 0.548 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/glass_ripple.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/glass_ripple.json) |
| guided_arc | 0.472 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/guided_arc.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/guided_arc.json) |
| heart_skip | 0.489 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/heart_skip.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/heart_skip.json) |
| heartbreak | 0.82 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/heartbreak.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/heartbreak.json) |
| heavy_landing | 0.151 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/heavy_landing.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/heavy_landing.json) |
| hem_trim | 0.504 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/hem_trim.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/hem_trim.json) |
| hover_dust | 0.657 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/hover_dust.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/hover_dust.json) |
| howl_draft | 0.46 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/howl_draft.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/howl_draft.json) |
| knife_skip | 0.501 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/knife_skip.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/knife_skip.json) |
| loud_whisper | 0.82 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/loud_whisper.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/loud_whisper.json) |
| magpie_swap | 0.82 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/magpie_swap.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/magpie_swap.json) |
| mana_gather | 0.823 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/mana_gather.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/mana_gather.json) |
| needle_vent | 0.151 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/needle_vent.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/needle_vent.json) |
| nerve_static | 0.507 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/nerve_static.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/nerve_static.json) |
| night_escort | 0.481 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/night_escort.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/night_escort.json) |
| palm_mirror | 0.152 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/palm_mirror.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/palm_mirror.json) |
| pearl_lungs | 0.595 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/pearl_lungs.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/pearl_lungs.json) |
| plankton_step | 0.151 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/plankton_step.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/plankton_step.json) |
| prism_test | 0.769 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/prism_test.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/prism_test.json) |
| puffed_sulk | 0.152 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/puffed_sulk.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/puffed_sulk.json) |
| quickstep_veil | 0.619 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/quickstep_veil.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/quickstep_veil.json) |
| rave_pulse | 0.707 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/rave_pulse.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/rave_pulse.json) |
| realization | 0.97 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/realization.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/realization.json) |
| reel_jolt | 0.497 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/reel_jolt.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/reel_jolt.json) |
| rolling_voltage | 0.15 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/rolling_voltage.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/rolling_voltage.json) |
| rub_eyes | 0.481 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/rub_eyes.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/rub_eyes.json) |
| rune_overflow | 0.152 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/rune_overflow.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/rune_overflow.json) |
| salve_palm | 0.52 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/salve_palm.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/salve_palm.json) |
| scarlet_flurry | 0.559 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/scarlet_flurry.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/scarlet_flurry.json) |
| shadow_swim | 0.858 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/shadow_swim.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/shadow_swim.json) |
| silence_breaker | 0.82 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/silence_breaker.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/silence_breaker.json) |
| silkwall_absorb | 0.151 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/silkwall_absorb.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/silkwall_absorb.json) |
| sizzle_fat | 0.153 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/sizzle_fat.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/sizzle_fat.json) |
| slate_burststep | 0.647 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/slate_burststep.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/slate_burststep.json) |
| smoulder_sprint | 0.881 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/smoulder_sprint.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/smoulder_sprint.json) |
| soot_wipe | 0.513 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/soot_wipe.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/soot_wipe.json) |
| spell_hush | 0.855 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/spell_hush.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/spell_hush.json) |
| spring_splash | 0.842 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/spring_splash.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/spring_splash.json) |
| stain_spit | 0.534 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/stain_spit.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/stain_spit.json) |
| starfall_splint | 0.151 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/starfall_splint.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/starfall_splint.json) |
| steel_rake | 0.821 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/steel_rake.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/steel_rake.json) |
| straw_cutter | 0.601 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/straw_cutter.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/straw_cutter.json) |
| sweat_fan | 0.842 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/sweat_fan.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/sweat_fan.json) |
| temper_dip | 0.528 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/temper_dip.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/temper_dip.json) |
| thorn_surge | 0.701 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/thorn_surge.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/thorn_surge.json) |
| thunder_flower | 0.487 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/thunder_flower.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/thunder_flower.json) |
| toast_clink | 0.493 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/toast_clink.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/toast_clink.json) |
| tri_spiral | 0.518 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/tri_spiral.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/tri_spiral.json) |
| twilight_chord | 0.817 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/twilight_chord.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/twilight_chord.json) |
| uneasy_glance | 0.715 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/uneasy_glance.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/uneasy_glance.json) |
| vacuum_pierce | 0.517 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/vacuum_pierce.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/vacuum_pierce.json) |
| vent_latch | 0.618 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/vent_latch.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/vent_latch.json) |
| void_flame | 0.15 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/void_flame.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/void_flame.json) |
| weaver_sail | 0.82 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/weaver_sail.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/weaver_sail.json) |
| zipper_dash | 0.629 | [Frame pair](../skills/minecraft-particle/studies/1.26.71.1/zipper_dash.webp) · [Metrics](../skills/minecraft-particle/studies/1.26.71.1/zipper_dash.json) |
