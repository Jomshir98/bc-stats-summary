#!/usr/bin/env python

import csv
import requests
import sys
import datetime
from pathlib import Path

PROM_URL = "http://localhost:9090"
METRICS = [
	["bc_lag", "avg_over_time(bc_time_search[1d])"],
	["bc_online_players", "avg_over_time(bc_online_players[1d])"],
	["bc_public_players", "avg_over_time(bc_public_players[1d])"],
	["bc_public_rooms_games", "sum by (game) (avg_over_time(bc_public_rooms{game!=''}[1d]))"],
	["bc_public_rooms_spaces", "sum by (space) (avg_over_time(bc_public_rooms[1d]))"],
	["bcx_active_players", "avg_over_time(bcx_active[1d])"],
	["bcx_online_game_version", "sum by (gameVersion) (avg_over_time(bcx_online[1d]))"],
	["bcx_online_players", "sum(avg_over_time(bcx_online[1d]))"],
	["bcx_platform", "avg_over_time(bcx_platform[1d])"],
]

if len(sys.argv) != 3:
	print(f"Usage: {sys.argv[0]} <year> <month>")
	sys.exit(1)

year = int(sys.argv[1])
month = int(sys.argv[2])

starttimestamp = datetime.datetime(year, month, 1, tzinfo=datetime.timezone.utc).timestamp()
endtimestamp = (datetime.datetime(year + 1, 1, 1) if month == 12 else datetime.datetime(year, month + 1, 1)).timestamp()

Path(f"./data/{year}/{month:02d}").mkdir(parents=True, exist_ok=True)

for metric, query in METRICS:
	print(f"Collecting {metric}...")

	# Collect data
	resp = requests.get(f"{PROM_URL}/api/v1/query_range", params={ "query": query, "start": starttimestamp, "end": endtimestamp, "step": "1d" })
	resp.raise_for_status()
	results = resp.json()['data']['result']

	# Collect labels
	labels = set()
	for result in results:
		labels.update(result.get("metric", {}).keys())
	labels.discard("__name__")
	labels.discard("app")
	labels.discard("instance")
	labels.discard("job")

	orderedLabels = list(labels)
	orderedLabels.sort()

	# Output file
	with open(f"./data/{year}/{month:02d}/{metric}.csv", "w", newline="") as f:
		writer = csv.writer(f, lineterminator="\n")
		writer.writerow([*orderedLabels, "time", "value"])
		for result in results:
			labels = result.get("metric", {})
			for timestamp, val in result["values"]:
				writer.writerow([*[labels.get(k, "") for k in orderedLabels], timestamp, val])
