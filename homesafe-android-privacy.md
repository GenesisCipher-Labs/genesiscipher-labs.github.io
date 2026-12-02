---
title: HomeSafe for Android Privacy Policy
permalink: /privacy/android/
description: How HomeSafe for Android handles data.
---

# HomeSafe for Android Privacy Policy

Last updated: December 2, 2026

GenesisCipher Labs Private Limited is the data controller. HomeSafe has no account. Your HomeSafe records are processed and stored on your device only. A few features reach GenesisCipher Labs' own server at api.genesiscipherlabs.io, as described below, and never send it your location.

> HomeSafe is decision support, not a guarantee of safety, and it never contacts emergency services for you. See our [Terms & Emergency Services Disclaimer](/terms/android/).

This version covers 49 service areas: Delhi NCR, Mumbai, Bengaluru, Pune, Hyderabad, San Francisco, New York City, Los Angeles, Peninsula & South Bay, Chicago, Seattle, Boston, Miami, Dallas, Houston, Las Vegas, Toronto, Vancouver, Montréal, Barcelona, Amsterdam, London, Berlin, Rome, Paris, Buenos Aires, São Paulo, Rio de Janeiro, Perth, Sydney, Melbourne, Adelaide, Brisbane, Shanghai, Beijing, Hong Kong, Bangkok, Jakarta, Istanbul, Cairo, Milan, Cape Town, Manchester, Edinburgh, Birmingham, Dubai, Leeds, Glasgow and Abu Dhabi, within their mapped service envelopes. Capabilities differ by city. In-app route planning is withheld in Beijing and Shanghai in this build; their on-device directories and user-initiated emergency dialing remain available.

## Data handling

| Data | On-device use |
|---|---|
| Location, destinations and routes | Maps, routing, trip progress, arrival and safety information. |
| Saved places and trusted contacts | Remember places and prepare a message you decide whether to send. |
| Trip records, safety reports, chats and travel preferences | History, safety features and personalization. |
| Microphone input and notification settings | Optional speech input and trip reminders. |
| Ghost notes | Notes you leave at a spot (words, the spot’s coordinates and accuracy, a place name from the bundled city data, when left and opened) and friends’ notes from links, opened only at their spot. |
| Usual ways (only if you turn it on) | A rough outline of routes you arrive on, used to mark a planned route as “Your usual way”. |
| Plate photos and trip tool drafts | Plate Snap reads a photo you take and deletes it after reading; plate, phrase and group drafts stay in the open tool and are discarded when you close it or erase your data. |
| Home-screen widget | The city of your latest location fix, so the widget can show that city’s information. |

This data comes from information you enter or select and from permissions and sensors you enable. It is stored on your device. Speech is handled by your device's recognition service and may be sent to that provider if it cannot work offline.

The app contacts the following services directly:

| Service | Data and purpose |
|---|---|
| Nominatim, FOSSGIS OSRM (routing.openstreetmap.de), Overpass (overpass-api.de), OpenStreetMap/OpenFreeMap and Open-Meteo | Your IP address and the search, area, route or weather query needed to provide maps, routing and conditions. Place search works in every country. |
| Open-Meteo (weather forecasts) | To show hourly forecasts for a walk or drive, HomeSafe sends Open-Meteo the approximate (about 2 km) area of your destination, in addition to the area you start from, and your approximate current area when a trip is re-planned. Temperature and air-quality readings use a coarser area of about 10 km. No account, name or device identifier is sent, and HomeSafe does not store these forecasts. |
| US National Weather Service (api.weather.gov) | Your IP address only. In the 11 US service areas, active official alerts are requested with the city’s fixed county alert zones, identical for every user in that city. |
| United States Geological Survey (earthquake.usgs.gov) | Your IP address only. In the 44 US and international service areas, one fixed worldwide address with no query, identical for every user. No request is made in the five Indian service areas. |
| Environment and Climate Change Canada (api.weather.gc.ca) | Your IP address only. In Toronto, Vancouver and Montréal, official weather-alert bulletins are requested with the same fixed city-area rectangle for every user in that market. |
| NOAA Aviation Weather Center (aviationweather.gov) | Your IP address only, when you open the flight brief: four fixed public turbulence-advisory requests, identical for every user, carrying nothing about your flight, airports or location. |
| GenesisCipher Labs (api.genesiscipherlabs.io) | Your IP address and only what each feature needs, never a coordinate, account or device identifier. Delhi live buses: one request with no parameters. Station air quality in Indian cities: a fixed city key. Transit service alerts in San Francisco and Peninsula & South Bay: a fixed operator code. Spot signals and venue counts: the key of the launched city you are in or browsing, which tells the server that city and nothing finer. Everyone home?: the link's key, plus the display name you type and the status you tap. The server keeps no access logs. Rate limiting uses keyed digests of your network address, removed after about an hour. Details are below. |
| Google ML Kit (text recognition, translation) | Plate Snap reads your plate photo on your device, and the driver phrase card translates on your device. The first time you choose a language, its translation model downloads from Google. Google may receive device and app information, a per-installation identifier, performance measurements, configuration details and error codes for diagnostics. Google does not receive your photo, the recognized text or the text you translate. See [Google’s ML Kit data disclosure](https://developers.google.com/ml-kit/android-data-disclosure). |
| ntfy.sh | Guardian Live-Link is disabled in the current Android build. It does not publish a live trip or create a working tracking link. If enabled in a future release, the feature would send live location, ETA, distance, safety score, travel mode and destination label to this provider; anyone holding the link could view them. |
| Google Play Billing | Every HomeSafe feature is free in this version and HomeSafe does not connect to Google Play Billing. If paid features are offered in a future version, Google Play will handle the purchase and its price and terms will be shown before you buy; GenesisCipher Labs would not receive your card details. |

The National Weather Service, United States Geological Survey, Environment and Climate Change Canada and Aviation Weather Center requests contain no user coordinate, account identifier, destination or route; matching their answers to your city or route happens on your device. Outside the United States, only reported earthquakes of magnitude 4.5 and above are shown; smaller events may be missing, and an empty feed or a quiet alert feed is not an all-clear. Official alerts and earthquakes are shown for information and never change a route’s safety score. Environment and Climate Change Canada bulletins are shown in full in a separate panel. Data Source: Environment and Climate Change Canada. This licensed data is provided as is, without HomeSafe being endorsed by ECCC; the MSC Open Data licence governs it (https://eccc-msc.github.io/open-data/licence/readme_en/). If you open the flight brief, HomeSafe also requests the National Weather Service's Aviation Weather Center's public turbulence advisories from fixed addresses that are identical for every user; they carry nothing about your flight, airports or location, and the airports, departure time and flight number you enter are not stored.

Links you choose to tap, such as a venue’s website, a data source’s licence page or a helpline number, open in your browser, another app or the Phone app; those services see that request, and HomeSafe does not.

Data sent to these services is governed by their privacy terms. HomeSafe does not sell personal data and includes no advertising or analytics service of its own.

## Everyone home?, live buses, air quality, transit alerts and crowd reads

Everyone home? is a free board where friends tick themselves home after a night out. On Android you can join a night from a link; you cannot host one. Joining sends the display name you type (up to 24 characters); each status you tap sends that status. The link's key and your member key travel in a request header, never in a web address. GenesisCipher Labs' server keeps the night's title, when it started and ends, and each member's display name and status, and when it last changed. No location is sent or kept. The night and every name on it are deleted when it ends or its time runs out, and your row is deleted when you leave. This device keeps the link, your member key, the title and the end time until the night expires, you leave, or you erase your data.

Live bus positions in Delhi and station air quality in Indian cities come through the same server. The bus request carries no parameters, and the air-quality request carries only a fixed city key. Your phone picks the nearest bus or station itself and sends nothing back. The server reads Delhi Open Transit Data (credited “Data: Delhi Open Transit Data”) and CPCB via data.gov.in (credited “Air quality: CPCB via data.gov.in”) with the same fixed requests for every user, so those publishers receive nothing about you. These readings are shown for information only, never change a route's score, and a missing reading is not an all-clear. GenesisCipher Labs can switch either source off.

In San Francisco and Peninsula & South Bay, current transit service alerts from 511 SF Bay come through the same server. Your phone sends it only a fixed operator code (SF, CT, SC or BA, for Muni, Caltrain, VTA and BART) and no coordinate, destination, route, account or device identifier. The server asks api.511.org for that operator's alerts at most once every five minutes, with a key that only the server holds, so 511 receives nothing about you; your phone never contacts 511. Your phone keeps an alert in memory for at most 10 minutes. Alerts are shown on the planner with the credit “data provided by 511.org” and a link to 511.org, are for information only, never change a route's score, and a missing alert is not an all-clear. GenesisCipher Labs can switch this source off.

Spot signals and venue counts are what people on HomeSafe shared, read from the same server. On Android you can read them but not share them, and reading needs no account. Opening Area Pulse or Going out sends only the key of the launched city the place is in (for example “sanfrancisco”); that reveals the city, and no coordinate, place, account or device identifier is sent. Your phone picks out the reports near the place itself and sends nothing back. The server shows a spot signal only when at least three people agree and a place's count only at five or more arrivals in the last hour. Answers are kept in memory for a minute and never written to this device's storage; a read you hide stays hidden on this device until the app closes. These are what people shared, not safety ratings, and never change a route's score.

## Location and trips

During a live trip, HomeSafe keeps receiving your location while the screen is off or you are in another app, through a location service that Android shows as a notification for as long as it runs. It starts when you start a trip and stops when the trip ends. If you also allow location all the time, HomeSafe uses that only so a trip in progress can keep tracking after Android stops the app; it does not track you outside a trip.

During a trip, HomeSafe can show your ETA, travel mode, route rating and next turn on your lock screen and status bar, offers Quick Settings tiles, and offers an “I'm OK” shortcut on its app icon. These stay on your device.

During a live taxi or driving trip, the ride-to-foot handoff uses the speed, reported speed accuracy, position accuracy and time of accepted location readings on your device to notice when a ride appears to have become a walk. It keeps those values from about the last 75 seconds in memory and stores no additional coordinates or destination names. It can offer walking directions for the rest of the trip; your travel mode changes only if you choose. When HomeSafe is not on screen, it may show at most two notifications per trip, without a destination, place name or distance. Ending the trip or erasing your data clears these values. Choosing a different travel mode re-plans the trip from your current position with the same routing request as any other plan.

During a live trip, Quiet Handoff reads the kinds of audio output your phone is using, such as wired headphones, Bluetooth or the phone speaker. If external audio falls back to the phone or an unknown output, it pauses trip voice guidance and discards queued words; Resume voice restarts it. It never changes your saved mute preference. HomeSafe does not read or retain audio-device names or identifiers, record audio, or upload these values.

Arrival Shift compares later arrival estimates in the current trip with the first one, in memory only. It stores no additional coordinates or arrival history and never changes check-in timing.

Remember my usual ways is off until you turn it on in Settings. While it is on, each arrival by a route HomeSafe planned keeps a rough outline of that route on this device: the map squares of about 100 metres it passed through, the city, the travel mode, how many times you have arrived that way and the date of the latest arrival. It keeps no GPS track and no time of day, keeps at most 40 routes and drops one unused for 180 days. It only marks a planned route as “Your usual way”; it never changes a route's rating or order and is never uploaded. Turning it off, clearing the journal or deleting all data erases it, and your data export includes it.

## Bundled city knowledge

City knowledge on Android includes separate, read-only bundled extracts of Overture Places and Overture Transportation, limited to the app’s mapped service areas. The five Indian, 11 United States and 33 international city packs are reachable in this version and are installed with the app. Mapped names, categories, locations and source-supplied addresses support local place and street lookup. These dated map records do not establish current opening hours, staffing, pedestrian access, incidents or safety, and never change route scores. City lookup runs on your device, makes no request to Overture or its contributors, and adds no stored search history. The city data source details offer the public data and its license notices for export to everyone; that export contains no personal searches or trips. The data retains its source licenses. Those permissions apply to the city data, not to the HomeSafe app software. The bundled street database is derived from OpenStreetMap and available under the Open Database License 1.0 (© OpenStreetMap contributors). Some curated place and street descriptions draw on Wikipedia articles, which are available under the Creative Commons Attribution-ShareAlike 4.0 licence; those descriptions are available under the same licence, and every article used is listed, with a link, in Settings → Data sources → Wikipedia articles. Glasgow's mapped-area boundaries are the Scottish Government's Intermediate Zone Boundaries 2022, used under the Open Government Licence v3.0: Copyright Scottish Government, contains Ordnance Survey data © Crown copyright and database right 2024.

City and airport briefs are dated, cited offline reference facts. An absent fact is not an all-clear, and a city selection does not establish your location or jurisdiction. Source links open only when you choose them. A transit sign match establishes only mapped stop membership, not vehicle direction, current service or boarding access. These reference tools do not change route scores or check-in timing.

## Trip tools

Plate Snap opens your phone’s camera app only when you choose to take a photo. Google ML Kit reads the text in that photo on this device, and HomeSafe deletes the photo once it has been read, or when you erase your data. HomeSafe does not save the photo to your gallery, upload it or keep a camera history. Recognized text stays in the open tool for review and editing. A number plate is not verified vehicle identity.

The driver phrase card translates on this device with Google ML Kit after you choose a language. The first time, that language’s model downloads from Google, which needs a connection. HomeSafe operates no translation server and saves no translation history. Translation may be wrong; keep the original destination visible and confirm it with the driver.

Get Everyone Home keeps the names, chosen destinations, proposed drop-off order and arrival confirmations you record only in the open tool. Its distance comparison is straight-line geometry, not road directions, an arrival estimate or a safety ranking. HomeSafe cannot read your messages or receive replies from friends. Plate and group messages open your own messaging app for your review, addressed to contacts you choose; HomeSafe never sends a message automatically. Closing the tool or erasing your data clears this working group.

Year in Motion summarizes the current-year trip counters already kept on this device. It creates no additional trip history. A share contains aggregate counts and distances, no destination name, coordinate, route or contact, and sharing is your action through the Android share sheet.

## Ghost notes

Ghost notes (optional) let you leave a short note pinned to where you are standing. HomeSafe takes one location reading when you open Ghost notes, leave a note or ask to open notes, using precise location you have already granted; it never asks for permission or uses background location for this feature. A note you keep stays on this device with its words, the reading’s coordinates and accuracy, a place name from the bundled city data, and when it was left and opened, until you delete it or erase your data. Naming a spot runs on your device; no location is sent. A note for a friend travels inside the link you choose to share: its words, the spot’s coordinates to about one metre, the reading’s accuracy, when it was left, an expiry seven days later and any name you type sit in the part of the link after “#”, which browsers do not send to a website. HomeSafe receives no copy and runs no server for ghost notes, and anyone who has the link can read the note. The genesiscipher-labs.github.io page such a link opens is static, makes no network request and only hands the link to the app. When you open a friend’s link, HomeSafe keeps that note on this device until it expires or you delete it, and shows its words only when a reading places you within about 100 metres of the spot. HomeSafe cannot verify who made a link or the name on it. Ghost notes do not change route scores. Export includes your ghost notes and erasing your data removes them.

## Retention and control

On-device data remains until you delete it under **Settings → Privacy & data** or uninstall the app. Local safety reports expire after 90 days. Guardian Live-Link is disabled. Any messages shared through an earlier version or another service remain subject to that service’s retention policy. HomeSafe data is excluded from Android cloud backup and device transfer. Translation language models that ML Kit downloaded contain no personal data and are managed by Google’s ML Kit on your device.

You can view, export or delete HomeSafe data in the app and revoke permissions in Android Settings. These controls also let you withdraw consent. Shared files and messages must be deleted from the service or recipient to which you sent them.

Depending on where you live, you may have rights to access, correct, erase, restrict or obtain your personal data and to complain to a regulator. Email us to exercise any right involving data we can access or to raise a grievance. This address is also the grievance contact under India’s Digital Personal Data Protection Act.

HomeSafe is not directed to children under 13. We update this notice when our practices materially change.

Contact: GenesisCipher Labs Private Limited — [genesiscipherlabs@gmail.com](mailto:genesiscipherlabs@gmail.com)
