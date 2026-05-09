import json

# Realistic/approximate career stats for top NFL players
players = [
    # Quarterbacks
    {"name": "Tom Brady", "positions": ["QB"], "teams": ["NE", "TB"], "active": False,
     "stats": {"passing_yards": 89214, "passing_tds": 649, "rushing_yards": 1123, "rushing_tds": 28}},
    {"name": "Drew Brees", "positions": ["QB"], "teams": ["SD", "NO"], "active": False,
     "stats": {"passing_yards": 80358, "passing_tds": 571, "rushing_yards": 752, "rushing_tds": 25}},
    {"name": "Peyton Manning", "positions": ["QB"], "teams": ["IND", "DEN"], "active": False,
     "stats": {"passing_yards": 71940, "passing_tds": 539, "rushing_yards": 667, "rushing_tds": 18}},
    {"name": "Brett Favre", "positions": ["QB"], "teams": ["ATL", "GB", "NYJ", "MIN"], "active": False,
     "stats": {"passing_yards": 71838, "passing_tds": 508, "rushing_yards": 1844, "rushing_tds": 14}},
    {"name": "Aaron Rodgers", "positions": ["QB"], "teams": ["GB", "NYJ"], "active": True,
     "stats": {"passing_yards": 59055, "passing_tds": 475, "rushing_yards": 3466, "rushing_tds": 35}},
    {"name": "Patrick Mahomes", "positions": ["QB"], "teams": ["KC"], "active": True,
     "stats": {"passing_yards": 28424, "passing_tds": 219, "rushing_yards": 1936, "rushing_tds": 12}},
    
    # Running Backs
    {"name": "Emmitt Smith", "positions": ["RB"], "teams": ["DAL", "ARI"], "active": False,
     "stats": {"rushing_yards": 18355, "rushing_tds": 164, "carries": 4409, "receptions": 515}},
    {"name": "Walter Payton", "positions": ["RB"], "teams": ["CHI"], "active": False,
     "stats": {"rushing_yards": 16726, "rushing_tds": 110, "carries": 3838, "receptions": 492}},
    {"name": "Barry Sanders", "positions": ["RB"], "teams": ["DET"], "active": False,
     "stats": {"rushing_yards": 15269, "rushing_tds": 99, "carries": 3062, "receptions": 352}},
    {"name": "Adrian Peterson", "positions": ["RB"], "teams": ["MIN", "NO", "ARI", "WAS", "DET", "TEN", "SEA"], "active": False,
     "stats": {"rushing_yards": 14918, "rushing_tds": 120, "carries": 3230, "receptions": 305}},
    {"name": "Derrick Henry", "positions": ["RB"], "teams": ["TEN", "BAL"], "active": True,
     "stats": {"rushing_yards": 9502, "rushing_tds": 90, "carries": 2030, "receptions": 155}},
    {"name": "Christian McCaffrey", "positions": ["RB"], "teams": ["CAR", "SF"], "active": True,
     "stats": {"rushing_yards": 6185, "rushing_tds": 52, "carries": 1297, "receptions": 509, "receiving_yards": 4320}},

    # Wide Receivers
    {"name": "Jerry Rice", "positions": ["WR"], "teams": ["SF", "OAK", "SEA"], "active": False,
     "stats": {"receptions": 1549, "receiving_yards": 22895, "receiving_tds": 197, "drops": 40}},
    {"name": "Randy Moss", "positions": ["WR"], "teams": ["MIN", "OAK", "NE", "TEN", "SF"], "active": False,
     "stats": {"receptions": 982, "receiving_yards": 15292, "receiving_tds": 156, "drops": 35}},
    {"name": "Terrell Owens", "positions": ["WR"], "teams": ["SF", "PHI", "DAL", "BUF", "CIN"], "active": False,
     "stats": {"receptions": 1078, "receiving_yards": 15934, "receiving_tds": 153, "drops": 45}},
    {"name": "Larry Fitzgerald", "positions": ["WR"], "teams": ["ARI"], "active": False,
     "stats": {"receptions": 1432, "receiving_yards": 17492, "receiving_tds": 121, "drops": 29}},
    {"name": "Tyreek Hill", "positions": ["WR"], "teams": ["KC", "MIA"], "active": True,
     "stats": {"receptions": 717, "receiving_yards": 10139, "receiving_tds": 76, "drops": 25}},
    {"name": "Justin Jefferson", "positions": ["WR"], "teams": ["MIN"], "active": True,
     "stats": {"receptions": 392, "receiving_yards": 5899, "receiving_tds": 30, "drops": 10}},

    # Tight Ends
    {"name": "Tony Gonzalez", "positions": ["TE"], "teams": ["KC", "ATL"], "active": False,
     "stats": {"receptions": 1325, "receiving_yards": 15127, "receiving_tds": 111, "drops": 30}},
    {"name": "Rob Gronkowski", "positions": ["TE"], "teams": ["NE", "TB"], "active": False,
     "stats": {"receptions": 621, "receiving_yards": 9286, "receiving_tds": 92, "drops": 18}},
    {"name": "Travis Kelce", "positions": ["TE"], "teams": ["KC"], "active": True,
     "stats": {"receptions": 904, "receiving_yards": 11328, "receiving_tds": 74, "drops": 20}},

    # Defensive Players
    {"name": "Bruce Smith", "positions": ["DE"], "teams": ["BUF", "WAS"], "active": False,
     "stats": {"sacks": 200, "tackles": 1224, "interceptions": 2, "safeties": 0, "def_tds": 1}},
    {"name": "Reggie White", "positions": ["DE"], "teams": ["PHI", "GB", "CAR"], "active": False,
     "stats": {"sacks": 198, "tackles": 1111, "interceptions": 3, "safeties": 2, "def_tds": 2}},
    {"name": "Ray Lewis", "positions": ["LB"], "teams": ["BAL"], "active": False,
     "stats": {"sacks": 41.5, "tackles": 2059, "interceptions": 31, "safeties": 1, "def_tds": 3}},
    {"name": "Lawrence Taylor", "positions": ["LB"], "teams": ["NYG"], "active": False,
     "stats": {"sacks": 132.5, "tackles": 1089, "interceptions": 9, "safeties": 0, "def_tds": 2}},
    {"name": "Ed Reed", "positions": ["S"], "teams": ["BAL", "HOU", "NYJ"], "active": False,
     "stats": {"sacks": 6, "tackles": 643, "interceptions": 64, "safeties": 1, "def_tds": 9}},
    {"name": "Rod Woodson", "positions": ["CB", "S"], "teams": ["PIT", "SF", "BAL", "OAK"], "active": False,
     "stats": {"sacks": 13.5, "tackles": 1050, "interceptions": 71, "safeties": 0, "def_tds": 12}},
    {"name": "Aaron Donald", "positions": ["DT"], "teams": ["LAR"], "active": False,
     "stats": {"sacks": 111, "tackles": 543, "interceptions": 0, "safeties": 1, "def_tds": 0}},
    {"name": "T.J. Watt", "positions": ["LB"], "teams": ["PIT"], "active": True,
     "stats": {"sacks": 96.5, "tackles": 401, "interceptions": 7, "safeties": 0, "def_tds": 1}},
    {"name": "Myles Garrett", "positions": ["DE"], "teams": ["CLE"], "active": True,
     "stats": {"sacks": 88.5, "tackles": 305, "interceptions": 0, "safeties": 1, "def_tds": 1}},
    {"name": "Micah Parsons", "positions": ["LB"], "teams": ["DAL"], "active": True,
     "stats": {"sacks": 40.5, "tackles": 213, "interceptions": 0, "safeties": 0, "def_tds": 1}},
    {"name": "Sauce Gardner", "positions": ["CB"], "teams": ["NYJ"], "active": True,
     "stats": {"sacks": 0, "tackles": 132, "interceptions": 2, "safeties": 0, "def_tds": 0}},
    {"name": "DaRon Bland", "positions": ["CB"], "teams": ["DAL"], "active": True,
     "stats": {"sacks": 0, "tackles": 123, "interceptions": 14, "safeties": 0, "def_tds": 5}},
    {"name": "Deion Sanders", "positions": ["CB"], "teams": ["ATL", "SF", "DAL", "WAS", "BAL"], "active": False,
     "stats": {"sacks": 1, "tackles": 512, "interceptions": 53, "safeties": 0, "def_tds": 9}},
    {"name": "Jared Allen", "positions": ["DE"], "teams": ["KC", "MIN", "CHI", "CAR"], "active": False,
     "stats": {"sacks": 136, "tackles": 648, "interceptions": 6, "safeties": 4, "def_tds": 1}},
    {"name": "Justin Houston", "positions": ["LB"], "teams": ["KC", "IND", "BAL", "CAR"], "active": False,
     "stats": {"sacks": 112, "tackles": 510, "interceptions": 5, "safeties": 4, "def_tds": 0}}
]

with open("players.json", "w") as f:
    json.dump(players, f, indent=2)

print("players.json generated with offensive and defensive stats!")
