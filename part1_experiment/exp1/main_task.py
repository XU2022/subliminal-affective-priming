#!/usr/bin/python3
# -*- coding: utf-8 -*-

# 実験 1 本課題: 一瞬だけ顔（笑顔 / 無表情）を見せた後、絵画または図形を 1〜7 で評価する
# 流れ: 参加者情報 → 注視点 → マスク → 顔（1 フレーム）→ マスク → 絵画 / 図形（1 秒）→ 評価 をくり返す

import csv
from psychopy import gui, visual, event, clock, core
import random
import sys
import pandas as pd

# 参加者情報を入力する
sub_info = {'subNum': '', 'gender': ['male', 'female'],
            'age': '', 'handedness': ['right', 'left', 'both'],
            'pattern': ['11', '12', '21', '22'], 'run': ['1', '2'], 'date': ''}

inputDlg = gui.DlgFromDict(dictionary=sub_info, title='Main task',
                           order=['subNum', 'gender', 'age', 'handedness', 'pattern', 'run', 'date'])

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
Art_Type = []
Face_ID = []
Art_ID = []

# 回答
Rt_Aes = []  # 評価の反応時間
Resp_Aes = []  # 評価
Resp_Key = []

dots_time = []

# 結果ファイル
data_file = open(
    'data/main_task_{}_{}_{}_{}.csv'.format(sub_info['date'], sub_info['subNum'],
                                                            sub_info['pattern'], sub_info['run']),
    'a', encoding='utf-8', newline='')
csv_writer = csv.writer(data_file)
csv_writer.writerow(['SubjectNumber', 'Gender', 'Age', 'Handedness',
                     'Block', 'Run',
                     'Art_Group', 'Art_Type', 'Emotion_Cond',
                     'Resp_Aes', 'Rt_Aes', 'Art_ID', 'Face_ID'])
# 刺激

pattern_num = int(sub_info['pattern'])
print(pattern_num)

instruction_1 = visual.ImageStim(win, image='pic_instr/exp_instruction_1.png')
instruction_2 = visual.ImageStim(win, image='pic_instr/shape_ins.jpg')

exp1_end = visual.ImageStim(win, image='pic_instr/exp1_end.png')
exp_end = visual.ImageStim(win, image='pic_instr/exp_end.png')
block_end = visual.ImageStim(win, image='pic_instr/Block_instruction.png')
Cross = visual.ImageStim(win, image='pic_instr/Cross.png')
Aes_jude = visual.ImageStim(win, image='pic_instr/Aes_jude.png')
Noise = visual.ImageStim(win, image='noise/noise_M2.png')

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
# 刺激リストを読み込む
pattern_path = ('pattern/pattern_' + str(pattern_num) + '.csv')
df = pd.read_csv(pattern_path)

# リストの行番号: run 1 = 1〜180、run 2 = 181〜360（それぞれ前半 90 行がポジティブ、後半 90 行が中性）。1 ブロック = 45 + 45 試行
list_R1_G1 = list(range(1, 91))  # ポジティブ
list_R1_G2 = list(range(91, 181))  # 中性
list_R2_G1 = list(range(181, 271))  # ポジティブ
list_R2_G2 = list(range(271, 361))  # 中性

list_FP = list(range(1, 181))
list_FN = list(range(181, 361))

list_R1_b1 = []
list_R1_b2 = []
list_R2_b1 = []
list_R2_b2 = []

for i in range(45):
    target_po_R1_b1 = random.choice(list_R1_G1)
    target_ne_R1_b1 = random.choice(list_R1_G2)
    list_R1_b1.append(target_po_R1_b1)
    list_R1_b1.append(target_ne_R1_b1)
    list_R1_G1.remove(target_po_R1_b1)
    list_R1_G2.remove(target_ne_R1_b1)

    target_po_R1_b2 = random.choice(list_R1_G1)
    target_ne_R1_b2 = random.choice(list_R1_G2)
    list_R1_b2.append(target_po_R1_b2)
    list_R1_b2.append(target_ne_R1_b2)
    list_R1_G1.remove(target_po_R1_b2)
    list_R1_G2.remove(target_ne_R1_b2)

    target_po_R2_b1 = random.choice(list_R2_G1)
    target_ne_R2_b1 = random.choice(list_R2_G2)
    list_R2_b1.append(target_po_R2_b1)
    list_R2_b1.append(target_ne_R2_b1)
    list_R2_G1.remove(target_po_R2_b1)
    list_R2_G2.remove(target_ne_R2_b1)

    target_po_R2_b2 = random.choice(list_R2_G1)
    target_ne_R2_b2 = random.choice(list_R2_G2)
    list_R2_b2.append(target_po_R2_b2)
    list_R2_b2.append(target_ne_R2_b2)
    list_R2_G1.remove(target_po_R2_b2)
    list_R2_G2.remove(target_ne_R2_b2)

# ここから実験を始める
if pattern_num == 11:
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

if pattern_num == 12:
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

if pattern_num == 21:
    myMouse = event.Mouse(newPos=(0, -0.6))
    while not (myMouse.isPressedIn(ins_1)):
        if ins_1.contains(myMouse):
            ins_1.fillColor = 'red'
        else:
            ins_1.fillColor = 'white'

        instruction_2.draw()
        ins_1.draw()
        text_ins.draw()
        win.flip()
    win.flip()

if pattern_num == 22:
    myMouse = event.Mouse(newPos=(0, -0.6))
    while not (myMouse.isPressedIn(ins_1)):
        if ins_1.contains(myMouse):
            ins_1.fillColor = 'red'
        else:
            ins_1.fillColor = 'white'

        instruction_2.draw()
        ins_1.draw()
        text_ins.draw()
        win.flip()
    win.flip()

run_num = int(sub_info['run'])

for run in range(3 - run_num):  # run 1 から始めれば両方、run 2 から始めれば run 2 だけを行う
    block_num = 1
    if run_num == 2:
        if pattern_num == 11:
            myMouse = event.Mouse(newPos=(0, -0.6))
            while not (myMouse.isPressedIn(ins_1)):
                if ins_1.contains(myMouse):
                    ins_1.fillColor = 'red'
                else:
                    ins_1.fillColor = 'white'

                instruction_2.draw()
                ins_1.draw()
                text_ins.draw()
                win.flip()
            win.flip()
        if pattern_num == 12:
            myMouse = event.Mouse(newPos=(0, -0.6))
            while not (myMouse.isPressedIn(ins_1)):
                if ins_1.contains(myMouse):
                    ins_1.fillColor = 'red'
                else:
                    ins_1.fillColor = 'white'

                instruction_2.draw()
                ins_1.draw()
                text_ins.draw()
                win.flip()
            win.flip()
        if pattern_num == 21:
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
        if pattern_num == 22:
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

    for block in range(2):
        block_pic_path = ('pic_instr/Block' + str(block_num) + '.png')
        block_ins = visual.ImageStim(win, image=block_pic_path)
        block_ins.draw()
        win.flip()
        core.wait(1)

        # 90 試行
        for trial in range(90):
            if run_num == 1:
                if block_num == 1:
                    art_x_id = random.choice(list_R1_b1)
                    list_R1_b1.remove(art_x_id)
                else:
                    art_x_id = random.choice(list_R1_b2)
                    list_R1_b2.remove(art_x_id)

                if art_x_id < 91:
                    face_x_id = random.choice(list_FP)  # ポジティブ条件: 笑顔
                    list_FP.remove(face_x_id)
                else:
                    face_x_id = random.choice(list_FN)
                    list_FN.remove(face_x_id)

            if run_num == 2:
                if block_num == 1:
                    art_x_id = random.choice(list_R2_b1)
                    list_R2_b1.remove(art_x_id)

                else:
                    art_x_id = random.choice(list_R2_b2)
                    list_R2_b2.remove(art_x_id)

                if art_x_id < 271:
                    face_x_id = random.choice(list_FP)  # ポジティブ条件: 笑顔
                    list_FP.remove(face_x_id)
                else:
                    face_x_id = random.choice(list_FN)
                    list_FN.remove(face_x_id)

            # 刺激リストから、この試行の情報を取り出す
            Face_Path = df.values[face_x_id, 1]
            Art_Path = df.values[art_x_id, 2]
            Art_Group.append(df.values[art_x_id, 3])
            Art_Type.append(df.values[art_x_id, 4])

            Emotion_Cond.append(df.values[art_x_id, 5])
            Face_ID.append(df.values[face_x_id, 6])
            Art_ID.append(df.values[art_x_id, 7])

            Emotion_Face = visual.ImageStim(win, image=Face_Path)
            Target_Art = visual.ImageStim(win, image=Art_Path)

            # 注視点: 30〜90 フレーム（60 Hz で約 500〜1500 ミリ秒）
            for frame in range(random.randint(30, 90)):
                Cross.draw()
                win.flip()

            # マスク（6 フレーム）→ 顔（1 フレーム、60 Hz で約 16.7 ミリ秒）→ マスク（6 フレーム）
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

            # 1〜7 の評価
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
                                 block_num, run_num,
                                 Art_Group[trial], Art_Type[trial], Emotion_Cond[trial],
                                 Resp_Aes[trial], Rt_Aes[trial],
                                 Art_ID[trial], Face_ID[trial]
                                 ])

        Art_Group.clear()
        Art_Type.clear()
        Emotion_Cond.clear()
        Resp_Aes.clear()
        Rt_Aes.clear()
        Art_ID.clear()
        Face_ID.clear()

        block_num = block_num + 1
        if run_num == 2 and block_num > 2:
            break

        if run_num == 1 and block_num > 2:
            exp1_end.draw()
            win.flip()
            keys = event.waitKeys(keyList=['1', 'escape'])
            if 'escape' in keys:
                data_file.close()
                win.close()
                core.quit()

        else:
            myMouse = event.Mouse(newPos=(0, -0.6))
            while not (myMouse.isPressedIn(block_card_ins)):
                if block_card_ins.contains(myMouse):
                    block_card_ins.fillColor = 'red'
                else:
                    block_card_ins.fillColor = 'white'
                block_end.draw()
                block_card_ins.draw()
                text_block_ins.draw()
                win.flip()
            win.flip()

    run_num = run_num + 1

# 終了画面
exp_end.draw()
win.flip()
core.wait(2)

# ファイルと画面を閉じる
win.close()
data_file.close()

print('Succeed!')
