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

# Reply to /report: who to contact about wrong or missing data.
REPORT_MESSAGE = "Please contact @1337plummy on Discord about fixing anything wrong with the data the bot displays"
