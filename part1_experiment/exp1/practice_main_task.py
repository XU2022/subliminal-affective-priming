#!/usr/bin/python3
# -*- coding: utf-8 -*-

# 実験 1 本課題の練習

import csv
import time

from psychopy import gui, visual, event, clock, core
import random
import sys
import pandas as pd

# 参加者情報を入力する

sub_info = {'subNum': '', 'gender': ['male', 'female'],
            'age': '', 'handedness': ['right', 'left', 'both'],
            'pattern': ['1', '2'], 'date': ''}

inputDlg = gui.DlgFromDict(dictionary=sub_info, title='Main task practice',
                           order=['subNum', 'gender', 'age', 'handedness', 'pattern', 'date'])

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
Emotion_Cond = []  # 1 = ポジティブ、2 = 中性
Art_Group = []
Face_ID = []
Art_ID = []

# 回答
Rt_Aes = []  # 評価の反応時間
Resp_Aes = []  # 評価
Resp_Key = []

dots_time = []

# 結果ファイル
data_file = open(
    'pra_data/practice_{}_{}_{}.csv'.format(sub_info['date'], sub_info['subNum'],
                                                                 sub_info['pattern']),
    'a', encoding='utf-8', newline='')
csv_writer = csv.writer(data_file)
csv_writer.writerow(['SubjectNumber', 'Gender', 'Age', 'Handedness',
                     'Block',
                     'Emotion_Cond', 'Art_Group',
                     'Resp_Aes', 'Rt_Aes',
                     'Face_ID', 'Art_ID'])

# 説明の画像
instruction_1 = visual.ImageStim(win, image='pic_instr/exp_instruction_1.png')
exp_end = visual.ImageStim(win, image='pic_instr/exp_end.png')
Cross = visual.ImageStim(win, image='pic_instr/Cross.png')
Aes_jude = visual.ImageStim(win, image='pic_instr/Aes_jude.png')
Pra_ins = visual.ImageStim(win, image='pic_instr/pra_ins.png')
Noise = visual.ImageStim(win, image='noise/noise_M2.png')
card_vert = [[0.05, 0.05], [-0.05, 0.05], [-0.05, -0.05], [0.05, -0.05]]
ins = [[0.1, 0.1], [-0.1, 0.1], [-0.1, -0.1], [0.1, -0.1]]

ins_1 = visual.ShapeStim(win, lineColor=None,
                         fillColor='white',
                         opacity=1,
                         vertices=ins,
                         pos=(-0.02, -0.7))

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


    pattern_num = int(sub_info['pattern'])
    block_num = 1
    for run in range(0, 1):
        run_path = ('pattern/pra_pattern_' + str(pattern_num) + '.csv')
        df = pd.read_csv(run_path)

        art_nub = list(range(1, 6))  # 練習用リストの 1〜5 行目
        face_nub = list(range(1, 6))

        block_pic = visual.ImageStim(win, image='pic_instr/Block' + str(block_num) + '.png')
        block_pic.draw()
        win.flip()
        clock.wait(0.1)

        # 練習 5 試行
        for trial in range(5):
            x_id = random.choice(art_nub)
            art_nub.remove(x_id)
            face_x_id = random.choice(face_nub)
            face_nub.remove(face_x_id)

            # 刺激リストから、この試行の情報を取り出す
            Face_Path = df.values[face_x_id, 1]
            Art_Path = df.values[x_id, 2]
            
            Emotion_Cond.append(df.values[face_x_id, 3])
            Art_Group.append(df.values[face_x_id, 4])
            Face_ID.append(df.values[face_x_id, 5])
            Art_ID.append(df.values[x_id, 6])

            Emotion_Face = visual.ImageStim(win, image=Face_Path)
            Target_Art = visual.ImageStim(win, image=Art_Path)


            # 注視点: 30〜90 フレーム（60 Hz で約 500〜1500 ミリ秒）
            for frame in range(random.randint(30, 90)):
                Cross.draw()
                win.flip()

            # マスク（6 フレーム）→ 顔（1 フレーム）→ マスク（6 フレーム）
            for frame in range(6):
                Noise.draw()
                win.flip()

            Emotion_Face.draw()
            win.flip()

            for frame in range(6):
                Noise.draw()
                win.flip()

            # 評価する絵を 1 秒間表示する
            Target_Art.draw()
            win.flip()
            core.wait(1)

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
            # 空白: 30〜90 フレーム（約 500〜1500 ミリ秒）
            for frame in range(random.randint(30, 90)):
                win.flip()

            csv_writer.writerow([sub_info['subNum'], sub_info['gender'], sub_info['age'], sub_info['handedness'],
                                 block_num,
                                 Emotion_Cond[trial], Art_Group[trial],
                                 Resp_Aes[trial], Rt_Aes[trial],
                                 Face_ID[trial], Art_ID[trial]
                                 ])

        Emotion_Cond.clear()
        Art_Group.clear()
        Resp_Aes.clear()
        Rt_Aes.clear()
        Face_ID.clear()
        Art_ID.clear()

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
