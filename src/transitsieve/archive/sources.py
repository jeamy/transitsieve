"""Every archive address and query of the Kepler pilot, in one place, checked against the archives on 2026-12-06.

- NASA Exoplanet Archive TAP: the DR25 KOI table `Q1_Q17_DR25_KOI` (8,054 rows) and the DR25 stellar table
  `Q1_Q17_DR25_KS` (200,038 rows); names from `TAP_SCHEMA.tables`, not from memory.
- The DR25 simulations (docs/KeplerSimulated.html): the `kplr_dr25_inj{1,2,3}_plti.txt` tables (IPAC format) and the
  wget scripts of the injected light curves, one line per star and quarter: 585 MB (INJ1), 139 MB (INJ2), 39 MB (INJ3).
- MAST: a star's DR25 light curves under `missions/kepler/lightcurves/<kic4>/<kic9>/`, one `_llc.fits` per quarter
  (header `DATA_REL = 25`, `KEPLERID`, `QUARTER`, FITS `CHECKSUM`).
- The Villanova Kepler Eclipsing Binary Catalog (third revision, 2019-08-08, 2,920 rows): a Django form on its home
  page that answers with a CSV file for `format=file_csv` and the page's CSRF token.
"""

from __future__ import annotations

TAP = "https://exoplanetarchive.ipac.caltech.edu/TAP/sync"
SIMULATED = "https://exoplanetarchive.ipac.caltech.edu/data/KeplerData/Simulated"
MAST_LC = "https://archive.stsci.edu/missions/kepler/lightcurves"
VILLANOVA = "https://keplerebs.villanova.edu/"

KOI_TABLE = "Q1_Q17_DR25_KOI"
STELLAR_TABLE = "Q1_Q17_DR25_KS"

# only the columns the pilot uses: the sample's strata, the duration limit (radius, mass), the KOI cross-check
KOI_COLUMNS = ("kepid", "kepoi_name", "kepler_name", "koi_disposition", "koi_pdisposition", "koi_period",
               "koi_time0bk", "koi_duration", "koi_depth", "koi_model_snr", "koi_num_transits")
STELLAR_COLUMNS = ("kepid", "teff", "logg", "feh", "radius", "radius_err1", "radius_err2", "mass", "mass_err1",
                   "mass_err2", "dens", "kepmag", "nkoi", "ntce", "st_quarters", "dataspan", "dutycycle",
                   "rrmscdpp03p0", "rrmscdpp06p0", "rrmscdpp12p0", "st_delivname")


def tap_query(table: str, columns: tuple[str, ...]) -> str:
    return f"select {','.join(columns)} from {table} order by kepid"


def plti_url(run: int) -> str:
    return f"{SIMULATED}/kplr_dr25_inj{run}_plti.txt"


def injected_script_url(run: int) -> str:
    return f"{SIMULATED}/injected-light-curves-dr25-inj{run}.bat"


def lc_dir(kic: int) -> str:
    k = f"{kic:09d}"
    return f"{MAST_LC}/{k[:4]}/{k}/"
