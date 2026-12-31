# Exoplanets with hidden companion stars

**Two known planets, NGTS-31 b and Qatar-3 b, orbit stars with a close companion that their discovery papers do not mention. The planets are probably about 6 % and 5 % larger than published.**

A planet's size comes from how much starlight it blocks. If a second star hides in the same light, the planet looks
smaller than it is. This project checks 3 641 stars with transiting planets against the resolved pairs of Gaia DR4.

![Gaia brightness fails for very close pairs](results/gaia_vs_imaging.png)

## Findings

**1. NGTS-31 (TOI-2721) has a companion 0.31″ away.**

| Source | Separation | Direction | Brightness difference |
|---|---|---|---|
| SOAR speckle image, Oct 2021 ([ExoFOP](https://exofop.ipac.caltech.edu/tess/target.php?id=TOI-2721)) | 0.312″ | 314.5° | 2.2 mag (I) |
| Gemini speckle image, Mar 2024 (ExoFOP) | 0.305″ | 314.8° | 2.33 mag (832 nm) |
| Gaia DR4 | 0.303″ | 314.4° | not reliable this close |

The [discovery paper](https://doi.org/10.1093/mnras/stae2616) states that the SOAR image shows no companion and applies
no light correction. If the planet orbits the brighter star, its radius goes from 1.61 to about **1.71 Jupiter radii**.
The shift is inside the published error (±0.16). It uses the I-band difference in place of the TESS and NGTS bands
and does not redo the star's own radius. We found no published correction, after a short search.

**2. Qatar-3 has a companion 1.26″ away.** Gaia DR4 resolves it, 2.49 mag fainter (G) and about 760 au from the star.
The [discovery paper](https://arxiv.org/abs/1606.06882) does not mention it. Its transits were taken with defocused telescopes, so
the light of both stars was very likely measured together. If the planet orbits the brighter star, its radius goes from 1.096 to about
**1.15 Jupiter radii**. This is inside the published error (±0.14). It uses Gaia's G band in place of the bands of the
transits. On 31 December 2026 the NASA Exoplanet Archive listed the star as single, and we found no published correction.

**3. Do not use Gaia DR4 brightness for pairs closer than about 0.8″.** For 84 stars the companion was already seen in
high-resolution images, at a matching separation. The brightness difference is another matter: closer than 0.8″ it is
typically off by 0.75 mag, and by up to 2.6 mag. Used blindly, it would inflate planet radii by up to 36 %. Beyond
0.8″ the typical error is 0.2 mag, but 9 of 51 pairs are still off by more than 0.5 mag. The Gaia teams already
describe blended light in close pairs ([arXiv:2612.03650](https://arxiv.org/abs/2612.03650)).

**4. No new surprise among Kepler planets.** 123 stars listed as single in the NASA Exoplanet Archive have a bound
companion in Gaia DR4. Of the 83 with Kepler names, 68 were already imaged by 2017. The three strongest cases left
(Kepler-565, 1964, 1676) were published in 2018.

## Find what you need

| You want | Go to |
|---|---|
| Is my planet's star in a pair? | [`results/companions.csv`](results/companions.csv), 247 planets |
| How much would the radius change? | column `radius_factor_if_undiluted`, blank where Gaia brightness is unreliable |

`radius_factor_if_undiluted` assumes that the planet orbits the brighter star and that the published radius ignored the
companion. **Many papers did correct for it, so check before using it.** `archive_star_count` is the number of stars
in the NASA archive.

## Reproduce

Scripts in `code/`, run from the repository root in this order: `prep.py` (star lists), `tapf.sh` (Gaia archive queries),
`cruza.py` (match), `calibra.py` (comparison with images), `lista.py`, `exo.py` (ExoFOP), `publica.py` (clean table),
`figura.py`. Inputs go in `dados/`. Comments are in Portuguese.

Data: Gaia DR4, NASA Exoplanet Archive, ExoFOP, Furlan et al. 2017 ([arXiv:1612.02392](https://arxiv.org/abs/1612.02392)),
Ziegler et al. 2018 ([arXiv:1712.04454](https://arxiv.org/abs/1712.04454)).

## Limits

- Independent work, not peer reviewed.
- Outside Kepler, 40 stars listed as single have a companion here. We looked further only at the 12 systems where it could change the radius by 2 % or more.
  Besides the two above, the papers of K2-238, WTS-2, CoRoT-11, CoRoT-14 and WASP-155 already include the companion. For TOI-128, TOI-907, TOI-5319 and Kepler-460
  the companion is listed in ExoFOP, but we did not check whether the published radius includes it. TOI-5926 was not checked.
- Column `gaia_brightness_reliable` only means "0.8″ or wider". Outliers remain.
- WASP-155: Gaia and Gemini differ by ~3 mag for the companion at 2.9″. Unexplained.

## Cite and reuse

See [CITATION.cff](CITATION.cff). Code under the [MIT licence](LICENSE). Please also cite the data sources above.
