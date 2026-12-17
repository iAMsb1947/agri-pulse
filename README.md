# AGRI PULSE
Agricultural intelligence display for educational smart boards. No simulated prices or headlines.

## Deployment
In Settings > Pages > Source choose GitHub Actions. In Actions, run "Refresh and publish Agri Pulse" manually if necessary. After deployment succeeds, open https://iamsb1947.github.io/agri-pulse/ in Lively Wallpaper.

## Feeds
Google News RSS discovery (15-minute target, not independently verified; review terms before institutional display), UN Comtrade annual selected commodity trade (daily refresh check), Open-Meteo weather (15 minutes, model estimates), Frankfurter daily FX reference rate (hourly check), optional Nagpur district AGMARKNET sample (repository Actions secret MANDI_API_KEY). Display timestamps are shown; data can be delayed or unavailable. Transmission watch is educational, not measured statistical correlation. GitHub schedules can be delayed or disabled for inactive repositories. The display checks the published JSON every minute. No keys are exposed in the browser.

## Display
Fixed 1920 × 1080 logical canvas, scaled to fit the viewport without scrolling. Non-16:9 screens may have letterboxing. Paired trade bars, directional corridors, weather tiles, keyword-classified news counts, mandi bars and rotating headlines. No invented values; unavailable data are labeled. Refresh the wallpaper once to load a newly deployed interface.
