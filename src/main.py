from board_game.src.hand_operated import get_messy_poke,shuffle_deal_poke,calculate_player_scores,leader_sort
from board_game.src.poke_style import sort_list, show_players_score
from board_game.conf.setting import POKE_PLAYERS
from board_game.src.player_data import init_player
from loguru import logger


# 日志存储
logger.add("logs/poke.log", level="DEBUG", rotation="200 MB")
# logger.remove(handler_id=None)


def main():
    logger.info("程序初始化")
    # 初始化玩家得分列表
    init_player()
    # 生成一副新牌
    new_poke = get_messy_poke()
    # print(new_poke)
    pock_list = new_poke.copy()
    # print(POKE_PLAYERS)
    POKE_PLAYERS.append(POKE_PLAYERS.pop(0))
    poke_players = POKE_PLAYERS
    while True:
        true_game = input("请确认是否开始玩牌？ Y/N")
        if true_game.lower() == 'y':
            # 洗牌
            shuffle_deal_poke_dict = shuffle_deal_poke(pock_list,poke_players,3)
            # print(res)
            # 玩家牌型大小排序
            sorted_poke_player_list = sort_list(shuffle_deal_poke_dict)
            # 玩家顺序轮次赢家为庄家在最后
            poke_players = leader_sort(sorted_poke_player_list[0])
            # 计算玩家分数
            players_score = calculate_player_scores(sorted_poke_player_list[0])
            # 展示当前得分
            show_players_score(players_score)
        else:
            init_player()
            break



