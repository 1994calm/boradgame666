from board_game.conf.setting import POKE_NUMS, POKE_TYPE, POKE_PLAYERS
from board_game.src.player_data import show_player_score, update_player_score
from loguru import logger
import random

players_score = show_player_score()


# 生成牌
def get_messy_poke():
    poke_list = []
    poke_types = POKE_TYPE
    poke_nums = POKE_NUMS
    for p_type in poke_types:
        for p_num in poke_nums:
            poke_list.append(f"{p_type}{p_num}")
    logger.info("老板拿了一副新牌！")
    return poke_list


# 洗牌并发牌(庄家默认从第一个玩家开始，之后默认赢家为下一个庄家)
def shuffle_deal_poke(new_poke, players, num=3):
    players_dict = {}
    # 洗牌
    random.shuffle(new_poke)
    logger.info("庄家洗牌完成！")
    # 抬牌
    take_number = random.randint(1, len(new_poke) - len(players) * num)
    # 随机截取后半截的牌
    poke_under_list = new_poke[take_number + 1:]
    logger.info("庄家让左手第一个玩家抬牌！")
    # 取出要发的牌
    poke_send_list = poke_under_list[:len(players) * num]
    # 发牌到列表
    logger.info("庄家从右手第一个玩家开始发牌！")
    for psl in range(int(len(poke_send_list) / num)):
        players_dict.update({players[psl]: [poke_send_list[psl], poke_send_list[psl + len(players) * 1],
                                            poke_send_list[psl + len(players) * 2]]})
    logger.info("庄家发牌完成，请看牌！")
    return players_dict


# 处理牌型，生成新的列表
def handle_poke_style(poke_dict):
    end_poke_list = []
    for pr, dl in poke_dict.items():
        ttl = [dl[0][2:], dl[1][2:], dl[2][2:]]
        tl = ttl.copy()
        for i in range(len(ttl)):
            if ttl[i] == 'J':
                tl[i] = 11
            elif ttl[i] == 'Q':
                tl[i] = 12
            elif ttl[i] == 'K':
                tl[i] = 13
            elif ttl[i] == 'A':
                tl[i] = 14
            else:
                tl[i] = int(tl[i])
        tl.sort()
        if dl[0][2:] == dl[1][2:] == dl[2][2:]:
            end_poke_list.append(
                {'player': pr, 'poke': dl, 'poke_style': '6豹子', '1st': tl[2], '2nd': None, '3rd': None})
        else:
            if dl[0][:2] == dl[1][:2] == dl[2][:2]:
                if tl[0] + 1 == tl[1] == tl[2] - 1:
                    end_poke_list.append(
                        {'player': pr, 'poke': dl, 'poke_style': '5同化顺', '1st': tl[2], '2nd': None, '3rd': None})
                else:
                    end_poke_list.append(
                        {'player': pr, 'poke': dl, 'poke_style': '4同化', '1st': tl[2], '2nd': tl[1], '3rd': tl[0]})
            else:
                if tl[0] + 1 == tl[1] == tl[2] - 1:
                    end_poke_list.append(
                        {'player': pr, 'poke': dl, 'poke_style': '3顺子', '1st': tl[2], '2nd': None, '3rd': None})
                elif tl[0] == tl[1] or tl[1] == tl[2]:
                    if tl[0] == tl[1]:
                        end_poke_list.append(
                            {'player': pr, 'poke': dl, 'poke_style': '2对子', '1st': tl[1], '2nd': tl[2], '3rd': None})
                    elif tl[1] == tl[2]:
                        end_poke_list.append(
                            {'player': pr, 'poke': dl, 'poke_style': '2对子', '1st': tl[1], '2nd': tl[0], '3rd': None})
                else:
                    end_poke_list.append(
                        {'player': pr, 'poke': dl, 'poke_style': '1单张', '1st': tl[2], '2nd': tl[1], '3rd': tl[0]})
    return end_poke_list


# 上把赢家为庄家依次排序
def leader_sort(winner_dict):
    winner_player = winner_dict.get('player')
    winner_index = POKE_PLAYERS.index(winner_player)
    end_player_list = POKE_PLAYERS[winner_index + 1:]
    end_player_list.extend(POKE_PLAYERS[:winner_index + 1])
    return end_player_list


# 计算玩家分数
def calculate_player_scores(winner_dict):
    winner_player = winner_dict.get('player')
    winner_news = players_score.get(winner_player)
    score = int(winner_news.get('score')) + 10
    winner_num = int(winner_news.get('winner_num')) + 1
    players_score.update({winner_player: {'score': score, 'winner_num': winner_num,'game_num':winner_news.get('game_num')}})
    for pp in POKE_PLAYERS:
        temp_dict = players_score.get(pp)
        temp_dict.update({'game_num': int(temp_dict.get('game_num')) + 1})
        players_score.update({pp:temp_dict})
    update_player_score(players_score)
    logger.info(f"恭喜玩家{winner_player},本轮以{winner_dict.get('poke_style')[1:]}成为最大赢家,积10分")
    return players_score
