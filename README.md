# BC Stats Summary

This repository contains summary of BC statistics as collected by BCX stats bot, collecting publicly exposed data from BC server and data from BCX stats collection through version beep.

_Note, that data based on rooms might be inaccurate as BC server limits number of returned rooms per space, so some numbers might be lower than actual if there are more than 120 rooms at a time._

_Note, that only specified spaces are queried. If any future spaces are created or some communities use hidden ones, they will not be present in the results (same as private rooms). Queried spaces: `""`, `"X"`, `"M"`, `"Asylum"`_

_BCX stats are deduplicated based on `MemberNumber` before being included in the statistics._

# Contents

The `data` directory contains subdirectory for a year, and each year contains a subdirectory for a month.

Each month contains summaries containing averages for each day of the month.

## bc_lag

Contains average number in milliseconds a chat search query takes, measuring usual turn-around lag of BC server,

## bc_online_players

Contains average of `OnlinePlayers` from `ServerInfo` server message.

## bc_public_players

Contains average of characters present in public rooms, per space, queried periodically throughout the day.

## bc_public_rooms_games

Contains average of game rooms present in public, summed across spaces, queried periodically throughout the day.

## bc_public_rooms_spaces

Contains average of public rooms, per space, queried periodically throughout the day.

## bcx_active_players

Contains number of unique BCX users that were active during a specified "period" prior to the collection point.

"All" represents unique users since BCX went public (~ May 2021).

## bcx_online_game_version

Contains number of unique BCX users active within the last 30 minutes, averaged throughout the day.
Data is split based on BC version BCX was loaded into.

_Summing entries per timestamp will produce same result as `bcx_online_players`._

## bcx_online_players

Contains number of unique BCX users active within the last 30 minutes, averaged throughout the day.

## bcx_platform

Contains number of unique BCX users active within the last month.
Data is split based on Browser+OS estimation based on UserAgent sent by BCX as additional beep data.
