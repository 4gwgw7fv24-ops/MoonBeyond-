# Sound catalogue

Written by `python engine/sound/sfx.py catalogue`. Every sound is synthesised by [`sfx.py`](sfx.py); source: this repository; licence: original work of MoonEnterprises; cost: 0.

## Time

| Name | What it is | Use it for | Options (default) |
|---|---|---|---|
| `clock_tick` | One beat of a small mechanical clock: the lever lands, the case answers | clocks, seconds, waiting | pitch=1.0, tock=0 |
| `time_stop` | Everything stops at once: air pulled away, a deep fall, a thin glass ring left hanging | the moment the world freezes | d=2.6, pull=0.35 |
| `time_start` | Time runs again: a soft breath of air opens up and the room comes back | the world starting to move | d=1.6 |
| `suspended` | A held low tone with a slow beat inside it: something is not moving that should be | frozen scenes, tension, under a pause | d=4.0, low=55.0 |
| `alarm_beeps` | A bedside alarm heard from the pillow: three short beeps through a cheap speaker | morning, a loop back to the start | n=3, gap=0.085, pitch=1960.0 |

## Mind

| Name | What it is | Use it for | Options (default) |
|---|---|---|---|
| `synapse` | A handful of tiny electrical snaps running across the picture | nerve signals, thinking, data | d=0.8, n=12, pitch=1.0 |
| `power_down` | A machine losing power: the hum sinks, thins out and is gone | a brain, a ship or an idea switching off | d=1.1, start=196.0 |
| `switch_on` | A small warm click with a glow behind it: one thing comes on | an exception, a lamp, a decision | note=69 |

## Light

| Name | What it is | Use it for | Options (default) |
|---|---|---|---|
| `photon` | Light touching something: a clean glass point with a soft tail | a photon arriving, a mirror contact | note=88, soft=0.0 |
| `light_travel` | Light in flight: a faint moving shimmer, more felt than heard | following a photon through space | d=1.5, note=76, to=0.0, pan0=-0.5, pan1=0.5 |
| `go_dark` | The light goes out: warmth draws in to a point and closes | darkness, an eye closing, a cut to black | d=1.4 |

## Air

| Name | What it is | Use it for | Options (default) |
|---|---|---|---|
| `room_air` | The sound of a quiet bedroom with the window shut: almost nothing, but alive | under any indoor scene while time runs | d=6.0 |
| `open_air` | Open air: light wind moving past, no weather | outdoors, a street, height | d=6.0 |
| `breath_in` | Air going into a chest | breathing in | d=1.1 |
| `breath_out` | Air leaving a chest | breathing out, a sigh | d=1.1 |
| `air_flow` | A soft current of air with grains in it: many small things being carried | molecules moving, air flowing in | d=1.2, pan0=-0.6, pan1=0.2 |
| `air_sets` | Air setting hard: a dull knock and a few dry creaks | the air freezing solid | d=0.8 |
| `blocked_suck` | A breath against something shut: a short dry strain that gets nowhere | sucking on a straw when the air cannot move | d=0.55 |
| `air_pass` | Something large passing close: the body of the air, not a swish | one motivated camera move, a launch, a pass | d=1.0, lo=110.0, hi=900.0, peak=0.55, pan0=-0.5, pan1=0.5 |

## Body

| Name | What it is | Use it for | Options (default) |
|---|---|---|---|
| `cloth` | Clothing moving with an arm or a turn | any gesture that matters | d=0.4, weight=1.0 |
| `step` | A trainer landing on a hard floor: heel, then sole | steps, landing, a stumble | weight=1.0, soft=0.0 |
| `body_hit` | A whole person meeting something that does not give: hands, chest, the deep thump, then nothing | the one big comic impact in a film | d=1.6, hands=0.055 |
| `skin_slide` | Skin sliding down something smooth: it sticks, slips and sticks | a slow slide down glass | d=0.7, a=310.0, b=225.0 |
| `pop` | Suction letting go | a face, a cup or a seal coming off | pitch=1.0 |
| `soft_land` | Weight dropping into a padded seat or onto a mattress | sitting, lying down, landing | weight=1.0 |
| `bite` | One bite of something soft | eating | none |
| `blow` | A short puff at a candle | blowing something out | d=0.45 |
| `heartbeat` | Two heartbeats, from the inside | silence with a person in it | none |

## Object

| Name | What it is | Use it for | Options (default) |
|---|---|---|---|
| `string` | One steel string plucked and left to ring in a wooden body | guitar, a wave starting | note=45, d=2.2, bright=0.16, damp=0.9985 |
| `steel_click` | One steel ball meeting the next | a desk cradle, small metal, a clean point in time | pitch=1.0 |
| `tap` | A finger, a pen or a chess piece touching wood | taps, putting something down | pitch=1.0 |
| `button` | A solid button: down, and the click inside it | pressing something that matters | pitch=1.0 |
| `label` | A label or a stamp arriving: paper weight, no fanfare | a card, a tag, a title; use for a few, not for every one | pitch=1.0 |
| `paper` | Paper or card sliding a short way | a reminder pushed aside, a page | d=0.4 |
| `servo` | A small electric motor turning: a helpful machine | robots, mechanisms | d=0.5, a=150.0, b=250.0 |
| `marker` | A single quiet marker for a number or a result: round, short, not a bell | a figure appearing, a reading, a count | note=69 |

## Space

| Name | What it is | Use it for | Options (default) |
|---|---|---|---|
| `ship_hum` | Inside a ship: a low steady engine felt through the floor | any cabin scene | d=6.0, pitch=1.0 |
| `engines` | Engines taking hold: the rumble rises from the floor, no explosion | a launch, leaving, speed | d=2.4, peak=0.35 |
| `reveal` | A deep soft note opening under an idea: scale, not drama | a revelation; two or three in a film at most | d=3.2, note=38 |
| `jet_far` | Jets far overhead | aircraft seen from a distance | d=3.0, pan0=-0.6, pan1=0.6 |
