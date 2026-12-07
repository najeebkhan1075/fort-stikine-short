# Sultana Steamboat - soundtrack cue sheet

All sound is original: synthesized in numpy/scipy by `sfx_gen.py` / `instruments.py`, placed by `sfx.py` / `music.py`, mixed by `mix.py`.
Voice = `voice/voice.wav`, gain only (no EQ, no compression, no pitch).

## Files
| file | content |
|---|---|
| `mix.wav` | final mix, 48 kHz, stereo, 24-bit, 3,180,894 samples = 66.269 s |
| `stem_voice.wav` / `stem_music.wav` / `stem_sfx.wav` | stems at mix gain (they sum to the mix before the master limiter) |

## Master loudness (own BS.1770-4 meter)
- Integrated **-14.0 LUFS**, true peak **-1.2 dBTP**, LRA 3.3 LU, max momentary -8.2 LUFS, max short-term -11.0 LUFS
- Stems: voice -13.9 LUFS, music -24.6 LUFS, sfx -30.0 LUFS (voice gain +7.12 dB, same gain on every stem)
- Master limiter (4x oversampled look-ahead, ceiling -1.2 dBTP): max gain reduction 4.26 dB, active (>0.1 dB) on 12.74 % of samples, >0.5 dB on 5.64 %

ffmpeg ebur128 cross-check:
```
Summary:
  Integrated loudness:
    I:         -14.0 LUFS
    Threshold: -24.2 LUFS
  Loudness range:
    LRA:         3.3 LU
    Threshold: -34.3 LUFS
    LRA low:   -16.1 LUFS
    LRA high:  -12.8 LUFS
  True peak:
    Peak:       -1.2 dBFS
```

## Voice on top: per-section loudness (LUFS, integrated per stem, at mix gain)
bed = music + sfx. margin = voice - bed (integrated over the section). speech median / p10 = median and 10th percentile of the 400 ms momentary margin (voice - bed) over windows centred on spoken words.

| section (shots) | time s | voice | music | sfx | bed | margin LU | speech median LU | speech p10 LU |
|---|---|---|---|---|---|---|---|---|
| hook | 0.00-5.45 | -11.6 | -21.1 | -43.4 | -21.0 | 9.5 | 10.3 | 4.0 |
| setting | 5.45-14.91 | -13.8 | -24.3 | -31.1 | -24.0 | 10.2 | 10.0 | 5.5 |
| action | 14.91-33.40 | -13.6 | -23.9 | -34.9 | -23.7 | 10.2 | 15.1 | 6.2 |
| burst (dropout) | 33.40-37.03 | -14.4 | -25.2 | -23.3 | -21.2 | 6.8 | 7.1 | -0.1 |
| return | 37.03-48.41 | -14.3 | -26.3 | -36.0 | -25.9 | 11.6 | 10.6 | 7.0 |
| bowl | 48.41-52.44 | -14.7 | -26.2 | -29.9 | -24.9 | 10.3 | 9.4 | 6.5 |
| consequence | 52.44-60.32 | -16.0 | -26.5 | -42.8 | -26.4 | 10.5 | 10.6 | 6.4 |
| callback | 60.32-66.27 | -16.0 | -40.7 | -38.8 | -38.5 | 22.5 | 24.3 | 16.0 |

## Music map (original march, Bb major, 120 bpm: quarter note = footfall)
Music target per section, LU under the voice (after a -3 dB speech duck keyed from words.json): hook -9.5, setting -10.5, action -10.0, return -12.0, bowl -11.5, consequence -10.5, callback -11.0. Applied section gains (dB): hook -10.9, setting -9.8, action -7.6, return -11.3, bowl -9.9, consequence -12.2, callback +29.0, dropout -7.6.

Rides (music only, dB): 5.90-6.50 s -3.0, 23.70-24.30 s -4.0, 58.20-59.10 s -3.0 - so quiet sentence-final words stay on top and the band blooms in the gaps after them.

| time s | frame | music |
|---|---|---|
| 0.00 | 0 | hook: theme A1-A2 tutti, 7 whistlers, tuba/after-beats/snare; snare fill 3.0-3.95 under 'killed eight people.' |
| 6.90 | 207 | setting: theme A1-A2 light (glock + fife, tuba on 1/3, horns on 2/4, light snare) |
| 8.40 | 252 | full band: theme A3-A4 (cymbal) under the great vat holding thousands of barrels of porter |
| 16.00 | 480 | action: soft oompah as Crick watches the hoop, snare roll crescendo into the dead stop |
| 18.10 | 543 | DEAD STOP on the burst - music silent through the burst, the wave and the deadpan |
| 42.35 | 1270 | warm return: pad Bb - Eb/Bb - Bb - F7, soft low brass, vibes on 'Luckily, the brewery survived...' |
| 54.50 | 1635 | balloon: music-box theme A1 over the balloon analogy |
| 57.00 | 1710 | consequence: march returns soft, 6 whistlers, theme A1-A2 |
| 63.40 | 1902 | callback: relaxed swung version, laid-back vibes melody, walking pizzicato bass, brushes |
| 67.20 | 2016 | final Bb chord on 'drowned in beer', rings out, faded to silence at 67.60 |

## SFX events
Level convention: every EVENT has a naive level (LU vs the voice stem, as the event's max momentary loudness); applied = naive - 6 dB (standard mix rule) + distance/intensity offsets. BEDS are integrated loudness, not reduced. 'mix LUFS' = the event's max momentary loudness in the final mix (voice stem = -13.9 LUFS integrated).

| # | time s | frame | cue | what | naive LU | applied LU | mix LUFS | pan |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.000 | 0.0 | amb_farm (bed, integrated) | Bombay harbour air: water, breeze, dock sounds (hook-setting) | -29 | -29.0 | -42.9 | +0.00 |
| 2 | 5.450 | 163.5 | family_murmur | dock crowd murmur | -10 | -16.0 | -30.0 | +0.00 |
| 3 | 22.983 | 689.5 | warning_clank | waiting ship: metal clank on dock | -7 | -13.0 | -26.9 | +0.00 |
| 4 | 29.898 | 896.9 | doors_smash | firefighters water rush | -5 | -11.0 | -24.9 | +0.00 |
| 5 | 29.900 | 897.0 | fall_whistle | smoke/fire whoosh below deck | -6 | -12.0 | -25.9 | +0.00 |
| 6 | 33.397 | 1001.9 | amb_blast (bed, integrated) | explosion rumble bed through blast and wreckage | -18 | -18.0 | -31.9 | +0.00 |
| 7 | 34.600 | 1038.0 | impact_boom | EXPLOSION: deep boom, then quiet | -4 | -10.0 | -23.9 | +0.00 |
| 8 | 34.600 | 1038.0 | release_clank | first explosion: heavy boom + debris | -3 | -9.0 | -22.9 | +0.00 |
| 9 | 35.400 | 1062.0 | exploded_hit | second blast debris thud | -6 | -12.0 | -25.9 | +0.00 |
| 10 | 36.200 | 1086.0 | house_wreck | debris rain across docks | -5 | -11.0 | -24.9 | +0.00 |
| 11 | 37.034 | 1111.0 | amb_farm2 (bed, integrated) | quiet harbour returns (deadpan-analogy-callback) | -30 | -30.0 | -43.9 | +0.00 |
| 12 | 37.034 | 1111.0 | cat_bell | gold recovered: soft metal clink | -16 | -22.0 | -35.9 | +0.20 |
| 13 | 39.980 | 1199.4 | chickens_gone | hushed dock murmur | -13 | -19.0 | -33.2 | +0.00 |
| 14 | 40.180 | 1205.4 | groans | quiet groans on 'Unluckily...' | -14 | -20.0 | -34.2 | +0.00 |
| 15 | 44.115 | 1323.5 | hands_strain | smouldering bale strain whoosh | -10 | -16.0 | -29.9 | +0.00 |
| 16 | 44.115 | 1323.5 | squeeze_creak | cotton bales creak beside matches | -9 | -15.0 | -28.9 | +0.00 |
| 17 | 48.415 | 1452.5 | empty_swell | smoulder swelling | -10 | -16.0 | -29.9 | +0.00 |
| 18 | 50.500 | 1515.0 | empty_pop | match catches: soft pop + thump | -5 | -11.0 | -24.9 | +0.00 |
| 19 | 52.439 | 1573.2 | survived_clank | clearing debris clanks | -11 | -17.0 | -30.9 | +0.00 |
| 20 | 60.321 | 1809.6 | crater_steps | dredger footsteps by harbour | -16 | -22.0 | -35.9 | +0.00 |
| 21 | 61.121 | 1833.6 | theatre_step | quiet footstep 2/3 by the crater | -16 | -22.0 | -35.9 | +0.20 |
| 22 | 61.921 | 1857.6 | theatre_step | quiet footstep 3/3 by the crater | -16 | -22.0 | -35.9 | +0.00 |
| 23 | 65.369 | 1961.1 | final_chime | soft triangle chime on the final chord | -12 | -18.0 | -31.9 | +0.30 |
