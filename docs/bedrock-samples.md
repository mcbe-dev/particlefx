# Bedrock and web frame samples

Bedrock 1.26.71.1, one cast per recipe. Each row is a **partial** observation.
The two renderers use independent random streams. The game clock is estimated from
the time the command returned and a 15 tick spawn delay. Frame capture latency,
tick timing and randomness limit precision. These samples establish visibility
and approximate motion, orientation, scale and persistence in one view.
They cannot establish exact lifetime, color accuracy or equivalence across devices.

To repeat, export the named recipes, use an empty dark chamber, hide the HUD
and spawn once at (0, preview.floor, preview.front) relative to the floor origin.
Aim at (0, 0.36 × preview.height, 0) from yaw 24° toward negative X from +Z,
elevation 24°, radius 0.88 × max(1.55, preview.width, preview.height).
Use a 640 × 354 capture. In Preview.timeline set every to zero, seed 42, 60 fps,
model none and the same eye and aim as the first-person sight. Render on black.
Place the top of the floor at y = 0 and use light blocks above it.
Subtract a pre-cast background and mask the tutorial overlay (x ≥ 395, y < 88). Keep pixels with any absolute channel difference
above 5 to include dark materials. Each cell gives nominal time, centroid x,y, bounding width x height in pixels and
principal axis in screen degrees (modulo 180). A dash means fewer than five pixels.
For round shapes the angle is unstable. Inspect large discrepancies manually.

The catalog binds each observation to the compiled JSON, preview inputs and decoded
textures including child layers. The historical 15 billboard observations were
pinned at migration time and keep their original limited scope. A changed revision
loses its badge until retested. Reserve Verified for a complete manual check and
Known differences for a reproduced mismatch. A static web warning is independent
of the in-game observation.

| Effect | Renderer | ~0.21 s | ~0.48 s | ~0.82 s | ~1.32 s |
| --- | --- | --- | --- | --- | --- |
| frost_shatter | Bedrock | 0.21s 296,194 314x180 -2° | 0.56s 344,246 196x171 -13° | 0.87s - | 1.32s - |
| frost_shatter | Web | 0.21s 311,188 164x127 -9° | 0.56s 358,192 253x196 -14° | 0.87s - | 1.32s - |
| drop_test | Bedrock | 0.21s 317,202 20x28 -88° | 0.57s 324,168 91x81 -40° | 0.97s 325,168 106x53 -25° | 1.35s - |
| drop_test | Web | 0.21s 322,160 17x17 45° | 0.57s 326,192 39x39 -50° | 0.97s 321,159 94x51 -2° | 1.35s 338,190 42x24 28° |
| thorn_surge | Bedrock | 0.21s 310,198 82x72 -40° | 0.70s 331,241 91x62 -29° | 1.25s - | 1.70s - |
| thorn_surge | Web | 0.21s 314,199 30x16 4° | 0.70s 330,193 97x67 -34° | 1.25s 304,243 21x25 -51° | 1.70s - |
| vent_latch | Bedrock | 0.21s 324,250 119x67 -16° | 0.62s 322,224 137x68 -14° | 1.13s 326,227 86x38 -9° | 1.63s - |
| vent_latch | Web | 0.21s 319,249 75x26 -16° | 0.62s 319,224 115x75 -15° | 1.13s 320,209 114x47 -13° | 1.63s - |
| quickstep_veil | Bedrock | 0.21s 269,224 74x171 -73° | 0.62s 299,182 150x157 -46° | 1.07s 387,219 13x55 87° | 1.55s - |
| quickstep_veil | Web | 0.21s 267,258 25x42 -82° | 0.62s 293,189 100x148 -60° | 1.07s 335,157 79x115 50° | 1.55s 376,244 4x5 90° |
| spell_hush | Bedrock | 0.21s 330,217 147x132 -20° | 0.85s 330,217 117x79 -15° | 1.36s 331,247 72x26 -14° | 1.64s - |
| spell_hush | Web | 0.21s 318,249 106x43 -16° | 0.85s 325,207 119x91 -13° | 1.36s 325,226 82x38 -14° | 1.64s - |
| tri_spiral | Bedrock | 0.21s 394,272 117x138 70° | 0.52s 440,268 176x149 -13° | 0.82s - | 1.32s - |
| tri_spiral | Web | 0.21s 345,232 50x65 -78° | 0.52s 410,281 143x171 -65° | 0.82s 461,249 109x138 42° | 1.32s - |
| reel_jolt | Bedrock | 0.21s 375,241 116x77 18° | 0.50s 436,308 138x129 37° | 0.82s 347,237 17x15 -35° | 1.32s - |
| reel_jolt | Web | 0.21s 350,216 65x22 -3° | 0.50s 381,247 117x86 40° | 0.82s 409,282 100x89 34° | 1.32s - |
| mana_gather | Bedrock | 0.21s 337,211 224x204 15° | 0.52s 278,186 188x233 -14° | 0.82s 325,187 255x221 27° | 1.32s 313,175 158x143 -63° |
| mana_gather | Web | 0.21s 406,131 113x118 53° | 0.52s 365,163 167x210 58° | 0.82s 324,179 194x194 -55° | 1.32s 310,158 156x154 -15° |
| cloak_runoff | Bedrock | 0.21s 301,187 75x51 -15° | 0.52s 282,182 121x52 -8° | 0.82s 273,196 154x48 -10° | 1.32s 264,233 145x32 -8° |
| cloak_runoff | Web | 0.21s 324,191 49x26 -20° | 0.52s 307,182 90x45 -19° | 0.82s 303,179 118x53 -14° | 1.32s 298,205 137x53 -13° |
| catch_gravel | Bedrock | 0.21s 337,292 66x32 -8° | 0.53s 326,282 70x45 -18° | 0.89s 335,273 106x57 -16° | 1.32s 325,297 152x74 -18° |
| catch_gravel | Web | 0.21s 335,279 52x21 -3° | 0.53s 329,269 52x38 -19° | 0.89s 328,259 68x43 -18° | 1.32s 330,270 115x55 -16° |
| loud_whisper | Bedrock | 0.21s 304,182 38x50 65° | 0.48s 290,187 46x78 84° | 0.82s 262,196 54x62 -60° | 1.32s - |
| loud_whisper | Web | 0.21s 309,179 20x11 -11° | 0.48s 302,186 41x61 69° | 0.82s 280,192 42x55 -69° | 1.32s - |
| silence_breaker | Bedrock | 0.21s 468,268 62x88 -68° | 0.48s 429,284 148x145 -51° | 0.82s 381,290 173x131 -36° | 1.32s 351,322 28x61 71° |
| silence_breaker | Web | 0.21s 448,252 29x41 -79° | 0.48s 424,258 99x118 -57° | 0.82s 382,272 144x107 -38° | 1.32s 343,292 62x82 74° |
| emote_tune | Bedrock | 0.21s 337,49 74x96 -68° | 0.48s 318,55 87x84 -50° | 0.82s 320,57 84x83 -52° | 1.32s 333,54 74x90 -65° |
| emote_tune | Web | 0.21s 335,71 61x79 -68° | 0.48s 328,78 61x71 -61° | 0.82s 313,74 75x71 -45° | 1.32s 335,71 61x80 -69° |
| droopy_gloom | Bedrock | 0.21s 348,147 26x38 -62° | 0.49s 353,156 22x55 -76° | 0.82s 358,165 25x39 -62° | 1.32s - |
| droopy_gloom | Web | 0.21s 343,151 17x21 -49° | 0.49s 344,159 20x38 -65° | 0.82s 350,167 21x35 -63° | 1.32s 356,173 3x3 0° |
| fern_walk | Bedrock | 0.21s 377,313 110x60 6° | 0.52s 396,323 122x66 12° | 0.85s 420,340 50x27 -12° | 1.32s - |
| fern_walk | Web | 0.21s 354,278 37x26 -24° | 0.52s 375,296 103x67 17° | 0.85s 405,327 123x66 36° | 1.32s - |
| weaver_sail | Bedrock | 0.21s 373,241 88x91 -39° | 0.50s 418,281 180x161 -38° | 0.82s 471,303 188x125 -10° | 1.32s - |
| weaver_sail | Web | 0.21s 351,220 38x37 -37° | 0.50s 387,252 136x135 -40° | 0.82s 428,290 166x142 -38° | 1.32s 475,303 166x93 -10° |
| forced_calm | Bedrock | 0.21s 299,193 46x32 -29° | 0.49s 283,206 65x39 -19° | 0.82s 264,226 54x49 -83° | 1.32s 266,248 38x17 3° |
| forced_calm | Web | 0.21s 308,187 36x25 -31° | 0.49s 294,197 51x32 -21° | 0.82s 283,211 61x42 -26° | 1.32s 271,232 49x25 13° |
| effect_instant_damage | Bedrock | 0.21s 369,222 185x90 2° | 0.52s 399,147 194x165 16° | 0.82s - | 1.32s - |
| effect_instant_damage | Web | 0.21s 285,152 122x74 -30° | 0.52s 299,132 111x75 5° | 0.82s 326,125 28x50 -64° | 1.32s - |
| night_escort | Bedrock | 0.21s 325,140 121x61 -9° | 0.48s 326,164 135x99 -8° | 0.82s 322,181 154x74 -11° | 1.32s 314,227 114x47 -21° |
| night_escort | Web | 0.21s 327,146 63x26 -9° | 0.48s 324,151 112x59 -8° | 0.82s 322,178 123x69 -10° | 1.32s 312,208 103x38 -17° |
| rub_eyes | Bedrock | 0.21s 329,165 45x15 -12° | 0.48s 330,163 47x19 -10° | 0.82s 335,163 44x18 -14° | 1.32s - |
| rub_eyes | Web | 0.21s 320,167 14x7 3° | 0.48s 329,167 28x10 -2° | 0.82s 329,170 38x18 -18° | 1.32s - |
| assassin_drop | Bedrock | 0.21s 328,247 150x79 -8° | 0.48s 327,260 203x96 -8° | 0.82s 327,259 99x52 -6° | 1.32s - |
| assassin_drop | Web | 0.21s 320,225 84x46 -10° | 0.48s 321,249 157x86 -14° | 0.82s 318,254 145x72 -16° | 1.32s - |
| knife_skip | Bedrock | 0.21s 386,230 89x85 -44° | 0.50s 331,286 90x115 -51° | 0.82s 256,339 16x8 -10° | 1.32s - |
| knife_skip | Web | 0.21s 392,203 28x66 -73° | 0.50s 355,240 73x76 -50° | 0.82s 295,293 44x84 -68° | 1.32s - |
| steel_rake | Bedrock | 0.21s - | 0.48s - | 0.82s 405,339 120x42 -5° | 1.32s - |
| steel_rake | Web | 0.21s - | 0.48s 458,347 43x20 -4° | 0.82s 404,334 109x53 -4° | 1.32s - |
| final_chord | Bedrock | 0.21s 328,200 79x58 -13° | 0.52s 325,172 128x95 -12° | 0.82s 319,155 139x104 -8° | 1.32s - |
| final_chord | Web | 0.21s 327,210 15x10 -1° | 0.52s 327,184 92x67 -19° | 0.82s 323,167 113x79 -15° | 1.32s 322,152 119x68 -4° |
| magpie_swap | Bedrock | 0.21s 359,233 64x65 37° | 0.49s 385,258 117x96 38° | 0.82s 441,299 165x103 25° | 1.32s - |
| magpie_swap | Web | 0.21s 342,215 55x29 9° | 0.49s 361,233 84x79 53° | 0.82s 402,271 90x108 41° | 1.32s 473,329 100x54 -19° |
| toast_clink | Bedrock | 0.21s 321,164 61x52 -29° | 0.49s 310,161 104x50 5° | 0.82s - | 1.32s - |
| toast_clink | Web | 0.21s 320,180 29x32 -57° | 0.49s 319,161 64x45 -20° | 0.82s 298,178 54x26 -6° | 1.32s - |
| temper_dip | Bedrock | 0.21s 331,192 95x88 -42° | 0.53s 316,169 145x97 -30° | 0.82s 294,148 142x55 -14° | 1.32s - |
| temper_dip | Web | 0.21s 341,199 36x38 -47° | 0.53s 325,185 102x81 -34° | 0.82s 305,167 118x56 -20° | 1.32s - |
| broadhead_cut | Bedrock | 0.21s 318,167 81x80 -19° | 0.50s 314,186 116x85 -14° | 0.82s 308,204 134x49 -14° | 1.32s - |
| broadhead_cut | Web | 0.21s 317,166 43x22 -11° | 0.50s 318,173 82x71 -13° | 0.82s 309,192 107x46 -13° | 1.32s - |
| spring_splash | Bedrock | 0.21s 318,205 127x121 -9° | 0.50s 319,199 214x180 -7° | 0.84s 320,243 242x184 6° | 1.32s - |
| spring_splash | Web | 0.21s 317,212 74x70 45° | 0.50s 317,196 143x127 -3° | 0.84s 321,213 193x164 -2° | 1.32s 296,294 22x14 -6° |
| soot_wipe | Bedrock | 0.21s 334,174 27x16 -0° | 0.51s 324,179 40x26 -23° | 0.82s 317,184 21x16 -18° | 1.32s - |
| soot_wipe | Web | 0.21s 336,175 18x12 14° | 0.51s 327,177 27x16 -16° | 0.82s 318,181 23x16 -23° | 1.32s - |
| heartbreak | Bedrock | 0.21s 319,108 132x92 -1° | 0.48s 318,108 162x108 -8° | 0.82s 318,153 186x104 -7° | 1.32s - |
| heartbreak | Web | 0.21s 319,140 82x73 -0° | 0.48s 319,122 108x76 -1° | 0.82s 319,134 130x87 -9° | 1.32s 324,193 148x63 -4° |
