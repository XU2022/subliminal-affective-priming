#!/usr/bin/python3
# -*- coding: utf-8 -*-

# 実験 2・3 気づきの確認（好みの評価つき）: 一瞬だけ見せた顔が、本当に見えていなかったかを調べる
# 流れ: 練習 → 本番 60 試行。絵画の好みを評価した後、2 つの顔から「さっき見た顔」を選ぶ

import csv
from psychopy import gui, visual, event, clock, core
import random
import sys
import pandas as pd

# 参加者情報を入力する
sub_info = {'subNum': '', 'pattern': [1, 2, 3]}

inputDlg = gui.DlgFromDict(dictionary=sub_info, title='Awareness test (liking)',
                           order=['subNum', 'pattern'])

if inputDlg.OK:
    print(sub_info)
else:
    print('user cancelled')
    sys.exit()

# 全画面で表示する（座標は画面の端を ±1 とする単位）
win = visual.Window(size=[1920, 1080], color='#010101', fullscr=True, units='norm')

event.Mouse(visible=False)


def quit_exp():
    """データファイルを閉じて、実験を終了する。"""
    pra_data_file.close()
    data_file.close()
    win.close()
    core.quit()


# データを一時的に入れるリスト
# 試行の情報: 練習
pra_Face1_ID = []
pra_Face2_ID = []
pra_Art_ID = []
pra_FacePattern = []  # DE（同じ人の別の表情）か DP（別の人の同じ表情）か
pra_ArtGroup = []

# 回答: 練習
pra_Rt_Like = []  # 評価の反応時間
pra_Rt_Face = []  # 顔を選ぶまでの反応時間
pra_Resp_Like = []  # 評価
pra_Resp_Face = []  # 選んだ顔が正しいか（T / F）
pra_Face1_pos = []
pra_Face2_pos = []
pra_Resp_pos = []

# 試行の情報: 本番
Face1_ID = []
Face2_ID = []
Art_ID = []
TaskPattern = []
FacePattern = []  # DE（同じ人の別の表情）か DP（別の人の同じ表情）か
ArtGroup = []

# 回答
Rt_Like = []  # 評価の反応時間
Rt_Face = []  # 顔を選ぶまでの反応時間
Resp_Like = []  # 評価
Resp_Face = []  # 選んだ顔が正しいか（T / F）
Face1_pos = []
Face2_pos = []
Resp_pos = []

# 結果ファイル: 練習
pra_data_file = open(
    'awareness_pra_data/awareness_practice_like_{}.csv'.format(sub_info['subNum']),
    'a', encoding='utf-8', newline='')
pra_csv_writer = csv.writer(pra_data_file)
pra_csv_writer.writerow(['SubjectNumber',
                         'Resp_Like', 'Resp_Face',
                         'Rt_Like', 'Rt_Face',
                         'Face1_ID', 'Face2_ID', 'Art_ID', 'Pattern', 'ArtGroup',
                         'Face1_pos', 'Face2_pos', 'Resp_pos'])

# 結果ファイル: 本番
data_file = open(
    'awareness_data/awareness_test_like_{}_{}.csv'.format(sub_info['subNum'], sub_info['pattern'], ),
    'a', encoding='utf-8', newline='')
csv_writer = csv.writer(data_file)
csv_writer.writerow(['SubjectNumber',
                     'Resp_Like', 'Resp_Face',
                     'Rt_Like', 'Rt_Face', 
                     'Face1_ID', 'Face2_ID', 'Art_ID', 'Pattern', 'ArtGroup',
                     'Face1_pos', 'Face2_pos', 'Resp_pos'])

# 刺激
pattern_num = int(sub_info['pattern'])
print(pattern_num)
# 刺激リストを読み込む
pattern_path = ('awareness_pattern/' + 'awareness_pattern_' + str(pattern_num) + '.csv')
df = pd.read_csv(pattern_path)

# 刺激リストの行番号
l_art = list(range(1, 61))
l_face1 = list(range(1, 61))  # 1〜30 行目: DE の試行、31〜60 行目: DP の試行
l_face2 = list(range(31, 61))

instruction_1 = visual.ImageStim(win, image='awareness_pic_instr/facetest_ins_like.png')
exp_end = visual.ImageStim(win, image='awareness_pic_instr/exp_end.png')
Cross = visual.ImageStim(win, image='awareness_pic_instr/Cross.png')
Noise_pic = visual.ImageStim(win, image='noise/noise_M2.png')
pra_start = visual.ImageStim(win, image='awareness_pic_instr/pra_startjpg.jpg')
pra_end = visual.ImageStim(win, image='awareness_pic_instr/pra_end.jpg')
Fexp_start = visual.ImageStim(win, image='awareness_pic_instr/Fexp_start.jpg')
block_ins = visual.ImageStim(win, image='pic_instr/Block_instruction.png')

card_vert = [[0.05, 0.05], [-0.05, 0.05], [-0.05, -0.05], [0.05, -0.05]]
ins = [[0.1, 0.1], [-0.1, 0.1], [-0.1, -0.1], [0.1, -0.1]]
block_card = [[0.2, 0.1], [-0.2, 0.1], [-0.2, -0.1], [0.2, -0.1]]
block_card_ins = visual.ShapeStim(win, lineColor=None,
                                  fillColor='white',
                                  opacity=1,
                                  vertices=block_card,
                                  pos=(0, -0.4))

ins_1 = visual.ShapeStim(win, lineColor=None,
                         fillColor='white',
                         opacity=1,
                         vertices=ins,
                         pos=(-0.02, -0.7))
pra_ins_left = visual.ShapeStim(win, lineColor=None,
                                fillColor='white',
                                opacity=1,
                                vertices=block_card,
                                pos=(-0.3, -0.4))

pra_ins_right = visual.ShapeStim(win, lineColor=None,
                                 fillColor='white',
                                 opacity=1,
                                 vertices=block_card,
                                 pos=(0.3, -0.4))
pra_jud_left = visual.ShapeStim(win, lineColor=None,
                                fillColor='white',
                                opacity=1,
                                vertices=block_card,
                                pos=(-0.4, -0.6))

pra_jud_right = visual.ShapeStim(win, lineColor=None,
                                 fillColor='white',
                                 opacity=1,
                                 vertices=block_card,
                                 pos=(0.4, -0.6))
card_1 = visual.ShapeStim(win, lineColor=None,
                          fillColor='white',
                          opacity=1,
                          vertices=card_vert,
                          pos=(-0.39, -0.4))
card_2 = visual.ShapeStim(win, lineColor=None,
                          fillColor='white',
                          opacity=1,
                          vertices=card_vert,
                          pos=(-0.26, -0.4))
card_3 = visual.ShapeStim(win, lineColor=None,
                          fillColor='white',
                          opacity=1,
                          vertices=card_vert,
                          pos=(-0.13, -0.4))
card_4 = visual.ShapeStim(win, lineColor=None,
                          fillColor='white',
                          opacity=1,
                          vertices=card_vert,
                          pos=(0, -0.4))
card_5 = visual.ShapeStim(win, lineColor=None,
                          fillColor='white',
                          opacity=1,
                          vertices=card_vert,
                          pos=(0.13, -0.4))
card_6 = visual.ShapeStim(win, lineColor=None,
                          fillColor='white',
                          opacity=1,
                          vertices=card_vert,
                          pos=(0.26, -0.4))
card_7 = visual.ShapeStim(win, lineColor=None,
                          fillColor='white',
                          opacity=1,
                          vertices=card_vert,
                          pos=(0.39, -0.4))

text_ins = visual.TextStim(win, text='Start',
                           height=0.1,
                           color='black',
                           pos=(-0.02, -0.7))

text_pra_left = visual.TextStim(win, text='もう一回練習',
                                height=0.1,
                                color='black',
                                pos=(-0.3, -0.4))

text_pra_right = visual.TextStim(win, text='本課題へ',
                                 height=0.1,
                                 color='black',
                                 pos=(0.3, -0.4))
text_jud_left = visual.TextStim(win, text='決定',
                                height=0.1,
                                color='black',
                                pos=(-0.4, -0.6))

text_jud_right = visual.TextStim(win, text='決定',
                                 height=0.1,
                                 color='black',
                                 pos=(0.4, -0.6))

text_block_ins = visual.TextStim(win, text='次のブロックへ',
                                 height=0.1,
                                 color='black',
                                 pos=(0, -0.4))

text1 = visual.TextStim(win, text='1',
                        height=0.1,
                        color='black',
                        pos=(-0.39, -0.4))
text2 = visual.TextStim(win, text='2',
                        height=0.1,
                        color='black',
                        pos=(-0.26, -0.4))
text3 = visual.TextStim(win, text='3',
                        height=0.1,
                        color='black',
                        pos=(-0.13, -0.4))
text4 = visual.TextStim(win, text='4',
                        height=0.1,
                        color='black',
                        pos=(0, -0.4))
text5 = visual.TextStim(win, text='5',
                        height=0.1,
                        color='black',
                        pos=(0.13, -0.4))
text6 = visual.TextStim(win, text='6',
                        height=0.1,
                        color='black',
                        pos=(0.26, -0.4))
text7 = visual.TextStim(win, text='7',
                        height=0.1,
                        color='black',
                        pos=(0.39, -0.4))

def pra_exp_Facetest():
    pra_file_path = 'awareness_pattern/awareness_pra_pattern.csv'
    pra_df = pd.read_csv(pra_file_path)

    pra_l_art = list(range(1, 5))
    pra_l_face1 = list(range(1, 5))
    pra_l_face2 = list(range(3, 5))  # 3〜4 行目: DP で使う別の人の顔

    pra_start.draw()
    win.flip()
    core.wait(2)

    # 練習 4 試行
    b = 0
    for pra_trial in range(4):
        pra_l_pos = [-0.4, 0.4]  # 左右の位置
        pra_art_x_id = random.choice(pra_l_art)
        pra_face1_x_id = random.choice(pra_l_face1)
        if pra_face1_x_id >= 3:  # 3〜4 行目: 別の人の顔（DP）
            pra_face2_x_id = random.choice(pra_l_face2)
            pra_l_face2.remove(pra_face2_x_id)
        else:
            pra_face2_x_id = pra_face1_x_id  # 1〜2 行目: 同じ人の別の表情（DE）。1 つ目の顔と同じ行を使う
        pra_l_art.remove(pra_art_x_id)
        pra_l_face1.remove(pra_face1_x_id)

        pra_pos1 = random.choice(pra_l_pos)
        pra_l_pos.remove(pra_pos1)
        pra_pos2 = random.choice(pra_l_pos)

        # 刺激リストから、この試行の情報を取り出す
        pra_Face1_Path = pra_df.values[pra_face1_x_id, 1]
        pra_Face2_Path = pra_df.values[pra_face2_x_id, 2]
        pra_Art_Path = pra_df.values[pra_art_x_id, 3]

        pra_FacePattern.append(pra_df.values[pra_face1_x_id, 4])
        pra_Face1_ID.append(pra_df.values[pra_face1_x_id, 5])
        pra_Face2_ID.append(pra_df.values[pra_face2_x_id, 6])
        pra_Art_ID.append(pra_df.values[pra_art_x_id, 7])
        pra_ArtGroup.append(pra_df.values[pra_art_x_id, 8])

        pra_Emotion_Face = visual.ImageStim(win, image=pra_Face1_Path)  # 一瞬だけ表示する顔
        pra_Target_Art = visual.ImageStim(win, image=pra_Art_Path)  # 評価する刺激
        pra_Face1_Jud = visual.ImageStim(win, image=pra_Face1_Path, pos=(pra_pos1, 0))  # 一瞬だけ表示した顔
        pra_Face2_Jud = visual.ImageStim(win, image=pra_Face2_Path, pos=(pra_pos2, 0))  # 表示していない方の顔
        pra_Face1_pos.append(pra_pos1)
        pra_Face2_pos.append(pra_pos2)

        event.Mouse(visible=False)

        # 注視点: 30〜90 フレーム（60 Hz で約 500〜1500 ミリ秒）
        for pra_frame in range(random.randint(30, 90)):
            Cross.draw()
            win.flip()

        # マスク（6 フレーム）→ 顔（1 フレーム、約 17 ミリ秒）→ マスク（6 フレーム）
        for pra_frame in range(6):
            Noise_pic.draw()
            win.flip()

        pra_Emotion_Face.draw()
        win.flip()

        for pra_frame in range(6):
            Noise_pic.draw()
            win.flip()

        # 評価する絵を 1 秒間表示する
        pra_Target_Art.draw()
        win.flip()
        core.wait(1)

        # 評価の目盛り
        pra_t1 = core.getTime()
        pra_low = 0
        pra_high = 100
        pra_markerStart = 100
        pra_scale_length = 1.5

        pra_scale = visual.RatingScale(win, low=pra_low, high=pra_high, precision=1, marker='triangle',
                                       markerColor='red',
                                       showValue=False,
                                       markerStart=pra_markerStart, size=pra_scale_length, pos=(0.0, 0.0),
                                       tickHeight=0,
                                       textSize=0.8,
                                       acceptText='決定', scale='',
                                       labels=['好きではない', '好き'],
                                       skipKeys=['None'])

        while pra_scale.noResponse:
            for aes_frame in range(1):
                pra_key = event.getKeys(keyList=['escape'])
                if len(pra_key) != 0:
                    if pra_key[0] == 'escape':
                        quit_exp()
                pra_scale.draw()
                win.flip()

        pra_response_jud = pra_scale.getRating()
        pra_Rt_Like.append(core.getTime() - pra_t1)
        pra_Resp_Like.append(pra_response_jud)

        win.flip()
        core.wait(0.1)

        if len(pra_Resp_Like) == b:
            pra_Resp_Like.append('None')
            pra_Rt_Like.append('None')

        # 顔の再認: さっき見た顔を選ぶ
        pra_t2 = core.getTime()
        pra_myMouse = event.Mouse(newPos=(0, -0.6))
        while any(pra_myMouse.getPressed()):  # 前のクリックが離されるまで待つ
            win.flip()
        while True:  # 左右どちらかのクリックを待つ
            pra_key = event.getKeys(keyList=['escape'])
            if len(pra_key) != 0:
                if pra_key[0] == 'escape':
                    quit_exp()

            if pra_jud_left.contains(pra_myMouse):
                pra_jud_left.fillColor = 'red'

            elif pra_jud_right.contains(pra_myMouse):
                pra_jud_right.fillColor = 'red'

            else:
                pra_jud_left.fillColor = 'white'
                pra_jud_right.fillColor = 'white'

            pra_jud_left.draw()
            pra_jud_right.draw()

            text_jud_left.draw()
            text_jud_right.draw()

            pra_Face1_Jud.draw()
            pra_Face2_Jud.draw()

            win.flip()

            if pra_myMouse.isPressedIn(pra_jud_left, buttons=[0]):
                pra_Resp_Face.append('T' if pra_pos1 == -0.4 else 'F')
                pra_Resp_pos.append(-0.4)
                pra_Rt_Face.append(core.getTime() - pra_t2)
                break

            if pra_myMouse.isPressedIn(pra_jud_right, buttons=[0]):
                pra_Resp_Face.append('T' if pra_pos1 == 0.4 else 'F')
                pra_Resp_pos.append(0.4)
                pra_Rt_Face.append(core.getTime() - pra_t2)
                break

        win.flip()
        core.wait(0.1)

        if len(pra_Resp_Face) == b:
            pra_Resp_Face.append('None')
            pra_Rt_Face.append('None')
            pra_Resp_pos.append('None')


        b = b + 1

        # 空白: 30〜90 フレーム（約 500〜1500 ミリ秒）
        for pra_frame in range(random.randint(30, 90)):
            win.flip()

        pra_csv_writer.writerow([sub_info['subNum'],
                                 pra_Resp_Like[pra_trial],
                                 pra_Resp_Face[pra_trial],
                                 pra_Rt_Like[pra_trial],
                                 pra_Rt_Face[pra_trial],
                                 pra_Face1_ID[pra_trial],
                                 pra_Face2_ID[pra_trial],
                                 pra_Art_ID[pra_trial],
                                 pra_FacePattern[pra_trial],
                                 pra_ArtGroup[pra_trial],
                                 pra_Face1_pos[pra_trial],
                                 pra_Face2_pos[pra_trial],
                                 pra_Resp_pos[pra_trial]
                                 ])

    pra_Resp_Like.clear()
    pra_Resp_Face.clear()
    pra_Rt_Like.clear()
    pra_Rt_Face.clear()
    pra_Face1_ID.clear()
    pra_Face2_ID.clear()
    pra_Art_ID.clear()
    pra_FacePattern.clear()
    pra_ArtGroup.clear()
    pra_Face1_pos.clear()
    pra_Face2_pos.clear()
    pra_Resp_pos.clear()


def cyc_Facetest():
    pra_exp_Facetest()
    event.clearEvents()
    end_pra_myMouse = event.Mouse(newPos=(0, 0))
    while True:
        while not (end_pra_myMouse.isPressedIn(pra_ins_left) or end_pra_myMouse.isPressedIn(pra_ins_right)):
            if pra_ins_left.contains(end_pra_myMouse):
                pra_ins_left.fillColor = 'red'
            elif pra_ins_right.contains(end_pra_myMouse):
                pra_ins_right.fillColor = 'red'
            else:
                pra_ins_left.fillColor = 'white'
                pra_ins_right.fillColor = 'white'

            key_pra = event.getKeys(keyList=['escape'])
            if len(key_pra) != 0:
                if key_pra[0] == 'escape':
                    quit_exp()

            pra_end.draw()
            pra_ins_left.draw()
            pra_ins_right.draw()
            text_pra_left.draw()
            text_pra_right.draw()
            win.setMouseVisible(True)
            win.flip()

        if end_pra_myMouse.isPressedIn(pra_ins_left, buttons=[0]):
            pra_exp_Facetest()
        if end_pra_myMouse.isPressedIn(pra_ins_right, buttons=[0]):
            break


# 本番

# 説明と練習
myMouse = event.Mouse(newPos=(0, -0.6))
while not (myMouse.isPressedIn(ins_1)):
    if ins_1.contains(myMouse):
        ins_1.fillColor = 'red'
    else:
        ins_1.fillColor = 'white'

    instruction_1.draw()
    ins_1.draw()
    text_ins.draw()
    win.flip()
win.flip()
event.Mouse(visible=False)
event.clearEvents()

# 練習
cyc_Facetest()

# 本課題の開始画面
Fexp_start.draw()
event.Mouse(visible=False)
win.flip()
core.wait(2)

# 60 試行

a = 0
for trial in range(60):
    event.Mouse(visible=False)
    l_pos = [-0.4, 0.4]  # 左右の位置
    art_x_id = random.choice(l_art)
    face1_x_id = random.choice(l_face1)
    if face1_x_id >= 31:  # 31〜60 行目: 別の人の顔（DP）
        face2_x_id = random.choice(l_face2)
        l_face2.remove(face2_x_id)
    else:
        face2_x_id = face1_x_id  # 1〜30 行目: 同じ人の別の表情（DE）。1 つ目の顔と同じ行を使う
    l_art.remove(art_x_id)
    l_face1.remove(face1_x_id)

    pos1 = random.choice(l_pos)
    l_pos.remove(pos1)
    pos2 = random.choice(l_pos)

    # 刺激リストから、この試行の情報を取り出す
    Face1_Path = df.values[face1_x_id, 1]
    Face2_Path = df.values[face2_x_id, 2]
    Art_Path = df.values[art_x_id, 3]

    FacePattern.append(df.values[face1_x_id, 4])
    Face1_ID.append(df.values[face1_x_id, 5])
    Face2_ID.append(df.values[face2_x_id, 6])
    Art_ID.append(df.values[art_x_id, 7])
    ArtGroup.append(df.values[art_x_id, 8])

    Emotion_Face = visual.ImageStim(win, image=Face1_Path)  # 一瞬だけ表示する顔
    Target_Art = visual.ImageStim(win, image=Art_Path)  # 評価する刺激
    Face1_Jud = visual.ImageStim(win, image=Face1_Path, pos=(pos1, 0))  # 一瞬だけ表示した顔
    Face2_Jud = visual.ImageStim(win, image=Face2_Path, pos=(pos2, 0))  # 表示していない方の顔

    Face1_pos.append(pos1)
    Face2_pos.append(pos2)

    event.clearEvents()
    event.Mouse(visible=False)

    # 注視点: 30〜90 フレーム（60 Hz で約 500〜1500 ミリ秒）
    for frame in range(random.randint(30, 90)):
        Cross.draw()
        win.flip()

    # マスク（6 フレーム）→ 顔（1 フレーム、約 17 ミリ秒）→ マスク（6 フレーム）
    for frame in range(6):
        Noise_pic.draw()
        win.flip()

    Emotion_Face.draw()
    win.flip()

    for frame in range(6):
        Noise_pic.draw()
        win.flip()

    # 評価する絵を 1 秒間表示する
    Target_Art.draw()
    win.flip()
    core.wait(1)

    # 評価の目盛り
    key = event.getKeys(keyList=['escape'])

    t1 = core.getTime()
    low = 0
    high = 100
    markerStart = 100
    scale_length = 1.5

    scale = visual.RatingScale(win, low=low, high=high, precision=1, marker='triangle',
                               markerColor='red',
                               showValue=False,
                               markerStart=markerStart, size=scale_length, pos=(0.0, 0.0),
                               tickHeight=0,
                               textSize=0.8,
                               acceptText='決定', scale='',
                               labels=['好きではない', '好き'])
    while scale.noResponse:
        for aes_frame in range(1):
            pra_key = event.getKeys(keyList=['escape'])
            if len(pra_key) != 0:
                if pra_key[0] == 'escape':
                    quit_exp()
            scale.draw()
            win.flip()

    response_jud = scale.getRating()
    Rt_Like.append(core.getTime() - t1)
    if response_jud is None:
        Resp_Like.append('None')
    else:
        Resp_Like.append(response_jud)

    win.flip()
    core.wait(0.1)

# 回答がなければ 'None' と記録する
    if len(Resp_Like) == a:
        Resp_Like.append('None')
        Rt_Like.append('None')

    # 顔の再認: さっき見た顔を選ぶ
    t2 = core.getTime()
    myMouse = event.Mouse(newPos=(0, -0.6))
    while any(myMouse.getPressed()):  # 前のクリックが離されるまで待つ
        win.flip()
    while True:  # 左右どちらかのクリックを待つ
        key = event.getKeys(keyList=['escape'])
        if len(key) != 0:
            if key[0] == 'escape':
                quit_exp()

        if pra_jud_left.contains(myMouse):
            pra_jud_left.fillColor = 'red'

        elif pra_jud_right.contains(myMouse):
            pra_jud_right.fillColor = 'red'

        else:
            pra_jud_left.fillColor = 'white'
            pra_jud_right.fillColor = 'white'

        pra_jud_left.draw()
        pra_jud_right.draw()

        text_jud_left.draw()
        text_jud_right.draw()

        Face1_Jud.draw()
        Face2_Jud.draw()

        win.flip()

        if myMouse.isPressedIn(pra_jud_left, buttons=[0]):
            Resp_Face.append('T' if pos1 == -0.4 else 'F')
            Resp_pos.append(-0.4)
            Rt_Face.append(core.getTime() - t2)
            break

        if myMouse.isPressedIn(pra_jud_right, buttons=[0]):
            Resp_Face.append('T' if pos1 == 0.4 else 'F')
            Resp_pos.append(0.4)
            Rt_Face.append(core.getTime() - t2)
            break

    win.flip()
    core.wait(0.1)

    # 回答がなければ 'None' と記録する
    if len(Resp_Face) == a:
        Resp_Face.append('None')
        Rt_Face.append('None')

    if len(Resp_pos) == a:
        Resp_pos.append('None')

    # 空白: 30〜90 フレーム（約 500〜1500 ミリ秒）
    for frame in range(random.randint(30, 90)):
        win.flip()

    a = a + 1

    csv_writer.writerow([sub_info['subNum'],
                         Resp_Like[trial],
                         Resp_Face[trial],
                         Rt_Like[trial],
                         Rt_Face[trial],
                         Face1_ID[trial],
                         Face2_ID[trial],
                         Art_ID[trial],
                         FacePattern[trial],
                         ArtGroup[trial],
                         Face1_pos[trial],
                         Face2_pos[trial],
                         Resp_pos[trial]
                         ])

    if a == 31:
        myMouse = event.Mouse(newPos=(0, -0.6))
        while not (myMouse.isPressedIn(block_card_ins)):
            if block_card_ins.contains(myMouse):
                block_card_ins.fillColor = 'red'
            else:
                block_card_ins.fillColor = 'white'
            block_ins.draw()
            block_card_ins.draw()
            text_block_ins.draw()
            win.flip()

Resp_Like.clear()
Resp_Face.clear()
Rt_Like.clear()
Rt_Face.clear()
Face1_ID.clear()
Face2_ID.clear()
Art_ID.clear()
FacePattern.clear()
ArtGroup.clear()
Face1_pos.clear()
Face2_pos.clear()
Resp_pos.clear()

# 終了画面
exp_end.draw()
win.flip()
event.waitKeys(keyList=['escape'])  # 実験者が Esc キーを押して終了する

# ファイルと画面を閉じる
pra_data_file.close()
data_file.close()
win.close()

print('Succeed!')
