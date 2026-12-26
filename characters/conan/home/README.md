# Conan's home: permanent set

The bedroom of someone fascinated by how the universe works. Use it whenever an episode starts, ends or explains something at his place.

| File | What it is |
|---|---|
| `home.py` | The room itself, modelled and rendered in Blender. Two ages (now, and ten years later) and two framings (whole room, and close on the bed) |
| `home.js` | Everything in it that is alive, drawn live over the room |
| `productions/MB001-TimeStops/plates/home*.webp` | The finished room pictures: `home`, `home10`, `homenear`, `homenear10` |

## Use it

    HOME.back([x, y, zoom], w, { score: [47, 0], robot: { ... } });     // room and every living prop
    const s = { ...HOME.actor([x, y, zoom], 1092), t, face: ... };       // stand him in it
    HOME.dust(c, t, 20);

`w` is the **room's own clock**. Hold it still and the whole room stops, mid-swing. Run it fast and years pass. That one number is how this set stops time.

## What can demonstrate what

| Prop | Good for |
|---|---|
| Newton's cradle | Momentum, energy, stopping time |
| Pendulum clock, hourglass, digital alarm | Time, periods, clocks that disagree |
| Orrery and model planets | Orbits, gravity, years |
| Telescope | Light, distance, looking into the past |
| Fossil skull, ammonites | Deep time, evolution |
| Robot arm at the chess table | Robotics, AI, probability. It is winning: the score is on the wall |
| Guitar and amplifier | Sound, waves, resonance |
| Periodic table, science books | Chemistry, anything |
| Plant | Growth, time-lapse |
| Window | Light, weather, the city outside changing |

## Ten years in one second

`HOME.back` also takes: `age` 0 to 1 (fading, dust heaps, webs), `plant` 0 to 1, `tro` 0 to 15 (the robot's chess trophies), `cal` (calendar year) with `flip` 0 to 1 (page tearing), `view` (what is outside: traffic learns to fly) and `lab: 1` (a clear wall for science demonstrations, without the telescope, plate `homelab`). Drive them all from one number: see `decade()` in MB001's `v5/film/70_flight.js`.

## House rules

- No pizza boxes, socks or general squalor. If something is out of place, it is because an experiment is still running.
- Jokes live on labels and book spines. Keep them clever and harmless.
- **Continuity:** the robot leads 47 to 0 when MB001 begins. Carry the score forward. The human never wins.
- **His name never appears.** The scoreboard says HUMAN, the letter from Space says DEAR HUMAN.
- Everything here is original work, so it needs no credit.
