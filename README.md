# wpbl-api-request-samples

This repository contains a recording of all API requests made from [https://stats.womensprobaseballleague.com](https://stats.womensprobaseballleague.com/games/qk2oug9ikob2a1hl) for the [San Francisco Fireballs versus Boston Hunters](https://stats.womensprobaseballleague.com/games/qk2oug9ikob2a1hl) game that took place on August 2, 2026.

# File Structure

* `/raw` -- Raw HAR files to be processed
* `/parsed/<YY-MM-DD>/<WPBL PATH>/<REQUEST METHOD>/<RESPONSE STATUS>/<HHMMSS>.json` -- One response file per parsed entry, sorted by date, path, request method, status code, and HHMMSS timestamp.

# Usage

Drop a HAR (HTTP Archive) file collected from the browser, then run:

```sh
python parse.py
```

# Data Collection

Additional data can be collected from live games (or any other WPBL data source, for that matter). You can do this via the browser by pressing F12 and navigating to the Network tab. Make sure network requests are recording.

When done collecting, filter by URL to ensure only WPBL requests are included, then download as HAR.

![Data collection example](/assets/data-collection-example.png)

# Contact

Ty Porter

tyler.b.porter@gmail.com
