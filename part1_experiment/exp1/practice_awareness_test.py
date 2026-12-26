#!/usr/bin/python3
# -*- coding: utf-8 -*-

# 実験 1 気づきの確認の練習

import csv
from psychopy import gui, visual, event, clock, core
import random
import sys
import pandas as pd

# 参加者情報を入力する

sub_info = {'subNum': '', 'gender': ['male', 'female'],
            'age': '', 'handedness': ['right', 'left', 'both'],
            'date': ''}

inputDlg = gui.DlgFromDict(dictionary=sub_info, title='Awareness test practice',
                           order=['subNum', 'gender', 'age', 'handedness', 'date'])

if inputDlg.OK:
    print(sub_info)
else:
    print('user cancelled')
    sys.exit()

# 全画面で表示する（座標は画面の端を ±1 とする単位）
win = visual.Window(size=[1920, 1080], color='#010101', fullscr=True, units='norm')

event.Mouse(visible=False)


def check_escape():
    """データファイルを閉じて、実験を終了する。"""
    if event.getKeys(keyList=['escape']):
        data_file.close()
        win.close()
        core.quit()


# データを一時的に入れるリスト
# 刺激リストから、この試行の情報を取り出す
Face1_ID = []
Face2_ID = []
Art_ID = []
Pattern = []  # DE（同じ人の別の表情）か DP（別の人の同じ表情）か

# 回答
Rt_Aes = []  # 評価の反応時間
RT_Face = []  # 顔を選ぶまでの反応時間
Resp_Aes = []  # 評価
Resp_Face = []  # 選んだ顔が正しいか（T / F）
Resp_Key = []

# 結果ファイル
data_file = open(
    'pra_data/awareness_practice_{}_{}.csv'.format(sub_info['date'], sub_info['subNum']),
    'a', encoding='utf-8', newline='')
csv_writer = csv.writer(data_file)
csv_writer.writerow(['SubjectNumber', 'Gender', 'Age', 'Handedness',
                     'Resp_Aes', 'Resp_Face',
                     'Rt_Aes', 'Rt_Face',
                     'Face1_ID', 'Face2_ID', 'Art_ID', 'Pattern'])

# 刺激
instruction_1 = visual.ImageStim(win, image='pic_instr/facetest_ins.png')
exp_end = visual.ImageStim(win, image='pic_instr/exp_end.png')
Cross = visual.ImageStim(win, image='pic_instr/Cross.png')
Aes_jude = visual.ImageStim(win, image='pic_instr/Aes_jude.png')
Pra_ins = visual.ImageStim(win, image='pic_instr/pra_ins.png')
Noise_pic = visual.ImageStim(win, image='noise/noise_M2.png')
card_vert = [[0.05, 0.05], [-0.05, 0.05], [-0.05, -0.05], [0.05, -0.05]]
ins = [[0.1, 0.1], [-0.1, 0.1], [-0.1, -0.1], [0.1, -0.1]]
ins_1 = visual.ShapeStim(win, lineColor=None,
                         fillColor='white',
                         opacity=1,
                         vertices=ins,
                         pos=(0, -0.7))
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
                           pos=(0, -0.7))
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

def exp():
    # 練習用の刺激リストを読み込む
    file_path = 'pattern/awareness_pra_pattern.csv'
    df = pd.read_csv(file_path)

    l_art = list(range(1, 5))
    l_face1 = list(range(1, 5))
    l_face2 = list(range(3, 5))  # 3〜4 行目: DP で使う別の人の顔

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

    # 練習 4 試行
    for trial in range(4):
        l_pos = [-0.4, 0.4]  # 左右の位置
        art_x_id = random.choice(l_art)
        face1_x_id = random.choice(l_face1)
        if face1_x_id >= 3:  # 3〜4 行目: 別の人の顔（DP）
            face2_x_id = random.choice(l_face2)
            l_face2.remove(face2_x_id)
        else:
            face2_x_id = face1_x_id  # 1〜2 行目: 同じ人の別の表情（DE）。1 つ目の顔と同じ行を使う
        l_art.remove(art_x_id)
        l_face1.remove(face1_x_id)

        pos1 = random.choice(l_pos)
        l_pos.remove(pos1)
        pos2 = random.choice(l_pos)

        # 刺激リストから、この試行の情報を取り出す
        Face1_Path = df.values[face1_x_id, 1]
        Face2_Path = df.values[face2_x_id, 2]
        Art_Path = df.values[art_x_id, 3]

        Pattern.append(df.values[face1_x_id, 4])
        Face1_ID.append(df.values[face1_x_id, 5])
        Face2_ID.append(df.values[face2_x_id, 6])
        Art_ID.append(df.values[art_x_id, 7])

        Emotion_Face = visual.ImageStim(win, image=Face1_Path)  # 一瞬だけ表示する顔
        Target_Art = visual.ImageStim(win, image=Art_Path)  # 評価する刺激
        Face1_Jud = visual.ImageStim(win, image=Face1_Path, pos=(pos1, 0))  # 一瞬だけ表示した顔
        Face2_Jud = visual.ImageStim(win, image=Face2_Path, pos=(pos2, 0))  # 表示していない方の顔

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

        # 1〜7 の評価
        Aes_jude.draw()
        win.flip()

        t1 = core.getTime()
        event.clearEvents()
        myMouse = event.Mouse(newPos=(0, -0.6))
        while any(myMouse.getPressed()):  # 前のクリックが離されるまで待つ
            win.flip()
        while True:  # 評価ボタンのクリックを待つ
            check_escape()

            if card_1.contains(myMouse):
                core.wait(0.1)
                card_1.fillColor = 'red'

            elif card_2.contains(myMouse):
                core.wait(0.1)
                card_2.fillColor = 'red'

            elif card_3.contains(myMouse):
                core.wait(0.1)
                card_3.fillColor = 'red'

            elif card_4.contains(myMouse):
                core.wait(0.1)
                card_4.fillColor = 'red'

            elif card_5.contains(myMouse):
                core.wait(0.1)
                card_5.fillColor = 'red'

            elif card_6.contains(myMouse):
                core.wait(0.1)
                card_6.fillColor = 'red'

            elif card_7.contains(myMouse):
                core.wait(0.1)
                card_7.fillColor = 'red'

            else:
                card_1.fillColor = 'white'
                card_2.fillColor = 'white'
                card_3.fillColor = 'white'
                card_4.fillColor = 'white'
                card_5.fillColor = 'white'
                card_6.fillColor = 'white'
                card_7.fillColor = 'white'

            Aes_jude.draw()
            card_1.draw()
            card_2.draw()
            card_3.draw()
            card_4.draw()
            card_5.draw()
            card_6.draw()
            card_7.draw()

            text1.draw()
            text2.draw()
            text3.draw()
            text4.draw()
            text5.draw()
            text6.draw()
            text7.draw()

            win.flip()

            if myMouse.isPressedIn(card_1, buttons=[0]):
                Resp_Aes.append(1)
                Rt_Aes.append(core.getTime() - t1)
                break

            if myMouse.isPressedIn(card_2, buttons=[0]):
                Resp_Aes.append(2)
                Rt_Aes.append(core.getTime() - t1)
                break

            if myMouse.isPressedIn(card_3, buttons=[0]):
                Resp_Aes.append(3)
                Rt_Aes.append(core.getTime() - t1)
                break

            if myMouse.isPressedIn(card_4, buttons=[0]):
                Resp_Aes.append(4)
                Rt_Aes.append(core.getTime() - t1)
                break

            if myMouse.isPressedIn(card_5, buttons=[0]):
                Resp_Aes.append(5)
                Rt_Aes.append(core.getTime() - t1)
                break

            if myMouse.isPressedIn(card_6, buttons=[0]):
                Resp_Aes.append(6)
                Rt_Aes.append(core.getTime() - t1)
                break

            if myMouse.isPressedIn(card_7, buttons=[0]):
                Resp_Aes.append(7)
                Rt_Aes.append(core.getTime() - t1)
                break

        win.flip()
        # 回答がなければ 'None' と記録する
        if len(Resp_Aes) < trial + 1:
            Resp_Aes.append('None')
            Rt_Aes.append('None')
        event.Mouse(visible=False)
        Face1_Jud.draw()
        Face2_Jud.draw()
        win.flip()
        
        # 顔の再認: さっき見た顔を選ぶ
        t1 = core.getTime()
        while True:
            key = event.waitKeys(keyList=['escape', 'v', 'n'])
            if len(key) != 0:
                RT_Face.append(core.getTime() - t1)
                Resp_Key.append(key[0])

                if key[0] == 'escape':
                    data_file.close()
                    win.close()
                    core.quit()
                else:
                    if key[0] == 'v':
                        if pos1 < 0:
                            Resp_Face.append('T')
                        else:
                            Resp_Face.append('F')
                    if key[0] == 'n':
                        if pos1 > 0:
                            Resp_Face.append('T')
                        else:
                            Resp_Face.append('F')
                break

        # 空白: 30〜90 フレーム（約 500〜1500 ミリ秒）
        for frame in range(random.randint(30, 90)):
            win.flip()

        csv_writer.writerow([sub_info['subNum'], sub_info['gender'], sub_info['age'], sub_info['handedness'],
                             Resp_Aes[trial], Resp_Face[trial],
                             Rt_Aes[trial], RT_Face[trial],
                             Face1_ID[trial], Face2_ID[trial], Art_ID[trial], Pattern[trial]
                             ])

    Resp_Aes.clear()
    Resp_Face.clear()
    Rt_Aes.clear()
    RT_Face.clear()
    Face1_ID.clear()
    Face2_ID.clear()
    Art_ID.clear()
    Pattern.clear()

    # 終了画面
    exp_end.draw()
    win.flip()
    core.wait(2)

    Pra_ins.draw()
    win.flip()


# 参加者が「本課題へ」を選ぶまで、練習をくり返す
def cyc():
    exp()
    while True:
        key1 = event.getKeys()
        if len(key1) != 0:
            if key1[0] == 'p':
                exp()
            if key1[0] == 'escape':
                data_file.close()
                win.close()
                core.quit()
            if key1[0] == 'q':
                break


cyc()

# 画面を閉じる
win.close()
data_file.close()
print('Succeed!')
