PING_PONG = { "type": 1 }
RESPONSE_TYPES =  {
    "PONG": 1,
    "ACK_NO_SOURCE": 2,
    "MESSAGE_NO_SOURCE": 3,
    "MESSAGE_WITH_SOURCE": 4,
    "ACK_WITH_SOURCE": 5
}

DYNAMODB_TABLE_NAME = "MBAACC-Frame-Data"
DYNAMODB_PARTITION_KEY = "character_name"
DYNAMODB_SORT_KEY = "moon"

# Maids (Hisui & Kohaku) moves depend on which maid is on point, so most inputs carry H/K.
MAIDS_CHAR_PATH = "Hisui_%26_Kohaku"
MAIDS_PREFIX_MESSAGE = ("Maids moves must be prefixed with H or K corresponding to the maid on point "
                        "(e.g. K214B) with exceptions for moves like 22D.")

# Reply to /report: who to contact about wrong or missing data.
REPORT_MESSAGE = "Please contact @1337plummy on Discord about fixing anything wrong with the data the bot displays"
