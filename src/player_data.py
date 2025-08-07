from board_game.conf.setting import PLAYER_SCORE_PATH, POKE_PLAYERS
from loguru import logger
import os
import json


# 展示玩家分数
def show_player_score():
    temp_data = {}
    if os.path.exists(PLAYER_SCORE_PATH):
        with open(PLAYER_SCORE_PATH, encoding='utf-8') as f:
            temp_data = json.load(f)
        logger.info(f"{PLAYER_SCORE_PATH}加载成功！")
        # print(temp_data)
    return temp_data


# 初始化玩家得分表
def init_player():
    temp_dict = {}
    for pp in POKE_PLAYERS:
        temp_dict.update({pp: {'score': 0, 'winner_num': 0,'game_num':0}})
    with open(PLAYER_SCORE_PATH, "w") as f:
        json.dump(temp_dict, f)


# 写入玩家分数
def update_player_score(temp_dict):
    with open(PLAYER_SCORE_PATH, "w") as f:
        json.dump(temp_dict, f)


