from board_game.src.hand_operated import handle_poke_style
from loguru import logger


# 数字和空转换两位字符
def str_two(s):
    r = 0
    if s:
        if len(str(s)) == 1:
            r = f"0{s}"
        else:
            r = str(s)
    else:
        r = '00'
    return r


# 排序
def sort_list(data_list):
    new_handle_poke_list = (handle_poke_style(data_list))
    sorted_poke_list = sorted(new_handle_poke_list,key=lambda item:
    int(item['poke_style'][0]+str_two(item['1st'])+str_two(item['2nd'])+str_two(item['3rd'])),reverse=True)
    for spl in sorted_poke_list:
        print(spl)
    return sorted_poke_list


# 展示当前局数
def show_players_score(players_score):
    print('*'*40)
    for pr,ps in players_score.items():
        print(f"玩家：{pr:^8} | 当前得分：{ps.get('score'):^5} | 已赢局数：{ps.get('winner_num')} | 总局数：{ps.get('game_num')}")
    print('*' * 40)
