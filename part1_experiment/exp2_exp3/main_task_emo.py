#!/usr/bin/python3
# -*- coding: utf-8 -*-

# 実験 2 本課題: 絵画を、課題 1・2 で美しさ（または好み）と感情価（ネガティブ〜ポジティブ）について評価する
# 絵は課題ごとに別の 90 枚。同じ絵を 2 回（笑顔の後、無表情の後）評価する
# 流れ: 参加者情報 → 課題 1（練習 → 3 ブロック）→ 課題 2（練習 → 3 ブロック）
# 1 試行: 注視点 → マスク → 顔（1 フレーム）→ マスク → 絵画（1 秒）→ 0〜100 で評価

import csv
from psychopy import gui, visual, event, clock, core
import random
import sys
import pandas as pd

# 参加者情報を入力する
sub_info = {'subNum': '', 'gender': ['male', 'female'],
            'age': '', 'handedness': ['right', 'left', 'both'],
            'pattern': ['1', '2', '3', '4'], 'task': ['1', '2'],
            'task_A': ['aes', 'like'],
            'block': ['1', '2', '3'], 'date': ''}

inputDlg = gui.DlgFromDict(dictionary=sub_info, title='Main task (valence)',
                           order=['subNum', 'gender', 'age', 'handedness', 'task_A',
                                  'pattern', 'task', 'block', 'date'])

if inputDlg.OK:
    print(sub_info)
else:
    print('user cancelled')
    sys.exit()

# 課題 A（美しさ / 好み）はリストの 'Aes' の行、課題 B（感情価）は 'Emo' の行を使う
TASKS_A = {
    'aes': {'code': 'Aes', 'instr': 'pic_instr/instr_AesTask.png', 'labels': ['美しくない', '美しい']},
    'like': {'code': 'Like', 'instr': 'pic_instr/instr_LikeTask.png', 'labels': ['好きではない', '好き']},
}
task_A = TASKS_A[sub_info['task_A']]
task_B = {'code': 'Emo', 'instr': 'pic_instr/instr_EmoTask.png', 'labels': ['ネガティブ', 'ポジティブ']}
task_code = {'Aes': task_A['code'], 'Emo': task_B['code']}

# 全画面で表示する（座標は画面の端を ±1 とする単位）
win = visual.Window(size=[1920, 1080], color='#010101', fullscr=True, units='norm')
event.Mouse(visible=False)


def quit_exp():
    """データファイルを閉じて、実験を終了する。"""
    data_file.close()
    data_file_pra.close()
    win.close()
    core.quit()


# データを一時的に入れるリスト
# 刺激リストから、この試行の情報を取り出す
Emotion_Cond = []  # 1 = ポジティブ、2 = 中性
Target_Set = []
Art_Type = []
Face_ID = []
Art_ID = []
Task = []

pra_Emotion_Cond = []
pra_Art_Group = []
pra_Face_ID = []
pra_Art_ID = []
pra_Emotion_Face = []
pra_Target_Art = []

# 回答
Rt_Aes = []  # 評価の反応時間
Resp_Aes = []  # 評価
Resp_Key = []

pra_Rt_Aes = []  # 評価の反応時間
pra_Resp_Aes = []  # 評価
pra_Resp_Key = []

dots_time = []

# 結果ファイル
# 本番のデータファイル
data_file = open(
    'data/main_task_' + task_A['code'] + task_B['code'] + '_{}_{}_{}_{}.csv'.format(sub_info['date'], sub_info['subNum'], 'pattern', sub_info['pattern'],
                                                  'start with task', sub_info['task'], 'block', sub_info['block']),
    'a', encoding='utf-8', newline='')
csv_writer = csv.writer(data_file)
csv_writer.writerow(['SubjectNumber', 'Gender', 'Age', 'Handedness',
                     'Task', 'Block', 'Art_ID', 'Face_ID',
                     'Target_Set', 'Emotion_Cond',
                     'Resp_Aes', 'Rt_Aes'])
# 練習のデータファイル
data_file_pra = open(
    'pra_data/practice_' + task_A['code'] + task_B['code'] + '_{}_{}_{}.csv'.format(sub_info['date'], sub_info['subNum'], 'pattern',
                                                            sub_info['pattern'],
                                                            'start with task', sub_info['task'], 'block',
                                                            sub_info['block']),
    'a', encoding='utf-8', newline='')
csv_writer_pra = csv.writer(data_file_pra)
csv_writer_pra.writerow(['SubjectNumber', 'Gender', 'Age', 'Handedness',
                         'Task', 'Block', 'Art_ID', 'Face_ID', 'Art_Group',
                         'Emotion_Cond', 'Resp_Aes', 'Rt_Aes'])

# 刺激
pattern_num = int(sub_info['pattern'])
print(pattern_num)
# 説明の画像
A_instruction = visual.ImageStim(win, image=task_A['instr'])
B_instruction = visual.ImageStim(win, image=task_B['instr'])

pra_start = visual.ImageStim(win, image='pic_instr/pra_start.jpg')
exp_start = visual.ImageStim(win, image='pic_instr/exp_start.jpg')
pra_end = visual.ImageStim(win, image='pic_instr/pra_end.jpg')

task1_end = visual.ImageStim(win, image='pic_instr/task1_end.jpg')
task2_end = visual.ImageStim(win, image='pic_instr/task2_end.jpg')

exp_end = visual.ImageStim(win, image='pic_instr/exp_end.png')
block_end = visual.ImageStim(win, image='pic_instr/Block_instruction.png')
Cross = visual.ImageStim(win, image='pic_instr/Cross.png')
Noise = visual.ImageStim(win, image='noise/noise_M2.png')


# ボタンと文字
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
                         pos=(0, -0.7))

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

text_ins = visual.TextStim(win, text='Start',
                           height=0.1,
                           color='black',
                           pos=(0, -0.7))

text_block_ins = visual.TextStim(win, text='次のブロックへ',
                                 height=0.1,
                                 color='black',
                                 pos=(0, -0.4))

text_pra_left = visual.TextStim(win, text='もう一回練習',
                                height=0.1,
                                color='black',
                                pos=(-0.3, -0.4))

text_pra_right = visual.TextStim(win, text='本課題へ',
                                 height=0.1,
                                 color='black',
                                 pos=(0.3, -0.4))

# 刺激リストを読み込む
pattern_path = ('pattern/' + 'pattern_' + str(pattern_num) + '.csv')
df = pd.read_csv(pattern_path)

# リストの行番号: 課題 1 = 1〜180、課題 2 = 181〜360（それぞれ前半 90 行がポジティブ、後半 90 行が中性）
list_task1_Condition_po_number = list(range(1, 91))
list_task1_Condition_ne_number = list(range(91, 181))
list_task2_Condition_po_number = list(range(181, 271))
list_task2_Condition_ne_number = list(range(271, 361))

list_task1_PositiveFace_number = list(range(1, 91))
list_task1_NeutralFace_number = list(range(91, 181))
list_task2_PositiveFace_number = list(range(181, 271))
list_task2_NeutralFace_number = list(range(271, 361))

task1_Block1_stimuli60 = []
task1_Block2_stimuli60 = []
task1_Block3_stimuli60 = []

task2_Block1_stimuli60 = []
task2_Block2_stimuli60 = []
task2_Block3_stimuli60 = []

for i in range(30):
    # 課題 1
    # ブロック 1
    target_task1_block1_cond_po = random.choice(list_task1_Condition_po_number)
    target_task1_block1_cond_ne = random.choice(list_task1_Condition_ne_number)
    task1_Block1_stimuli60.append(target_task1_block1_cond_po)
    task1_Block1_stimuli60.append(target_task1_block1_cond_ne)
    list_task1_Condition_po_number.remove(target_task1_block1_cond_po)
    list_task1_Condition_ne_number.remove(target_task1_block1_cond_ne)

    # ブロック 2
    target_task1_block2_cond_po = random.choice(list_task1_Condition_po_number)
    target_task1_block2_cond_ne = random.choice(list_task1_Condition_ne_number)
    task1_Block2_stimuli60.append(target_task1_block2_cond_po)
    task1_Block2_stimuli60.append(target_task1_block2_cond_ne)
    list_task1_Condition_po_number.remove(target_task1_block2_cond_po)
    list_task1_Condition_ne_number.remove(target_task1_block2_cond_ne)

    # ブロック 3
    target_task1_block3_cond_po = random.choice(list_task1_Condition_po_number)
    target_task1_block3_cond_ne = random.choice(list_task1_Condition_ne_number)
    task1_Block3_stimuli60.append(target_task1_block3_cond_po)
    task1_Block3_stimuli60.append(target_task1_block3_cond_ne)
    list_task1_Condition_po_number.remove(target_task1_block3_cond_po)
    list_task1_Condition_ne_number.remove(target_task1_block3_cond_ne)

    # 課題 2
    # ブロック 1
    target_task2_block1_cond_po = random.choice(list_task2_Condition_po_number)
    target_task2_block1_cond_ne = random.choice(list_task2_Condition_ne_number)
    task2_Block1_stimuli60.append(target_task2_block1_cond_po)
    task2_Block1_stimuli60.append(target_task2_block1_cond_ne)
    list_task2_Condition_po_number.remove(target_task2_block1_cond_po)
    list_task2_Condition_ne_number.remove(target_task2_block1_cond_ne)

    # ブロック 2
    target_task2_block2_cond_po = random.choice(list_task2_Condition_po_number)
    target_task2_block2_cond_ne = random.choice(list_task2_Condition_ne_number)
    task2_Block2_stimuli60.append(target_task2_block2_cond_po)
    task2_Block2_stimuli60.append(target_task2_block2_cond_ne)
    list_task2_Condition_po_number.remove(target_task2_block2_cond_po)
    list_task2_Condition_ne_number.remove(target_task2_block2_cond_ne)

    # ブロック 3
    target_task2_block3_cond_po = random.choice(list_task2_Condition_po_number)
    target_task2_block3_cond_ne = random.choice(list_task2_Condition_ne_number)
    task2_Block3_stimuli60.append(target_task2_block3_cond_po)
    task2_Block3_stimuli60.append(target_task2_block3_cond_ne)
    list_task2_Condition_po_number.remove(target_task2_block3_cond_po)
    list_task2_Condition_ne_number.remove(target_task2_block3_cond_ne)

    # 1 ブロック = ポジティブ 30 + 中性 30 試行。1 課題 = 180 試行


# ここから実験を始める
# 練習: 課題 A

def pra_exp_A():
    for pra_task in range(0, 1):
        pra_task_path = 'pattern/pra_pattern_A.csv'
        df_pra = pd.read_csv(pra_task_path)

        art_nub = list(range(1, 6))  # 練習用リストの 1〜5 行目
        face_nub = list(range(1, 6))

        task = task_A['code']
        block = int(1)

        # 練習 5 試行
        pra_a = 0
        for pra_trial in range(5):
            pra_x_id = random.choice(art_nub)
            art_nub.remove(pra_x_id)
            pra_face_x_id = random.choice(face_nub)
            face_nub.remove(pra_face_x_id)

            # 刺激リストから、この試行の情報を取り出す
            pra_Face_Path = df_pra.values[pra_face_x_id, 1]
            pra_Art_Path = df_pra.values[pra_x_id, 2]

            pra_Emotion_Cond.append(df_pra.values[pra_face_x_id, 3])
            pra_Art_Group.append(df_pra.values[pra_face_x_id, 4])
            pra_Face_ID.append(df_pra.values[pra_face_x_id, 5])
            pra_Art_ID.append(df_pra.values[pra_x_id, 6])

            Emotion_Face_pra = visual.ImageStim(win, image=pra_Face_Path)
            Target_Art_pra = visual.ImageStim(win, image=pra_Art_Path)


            event.Mouse(visible=False)
            # 注視点: 30〜90 フレーム（60 Hz で約 500〜1500 ミリ秒）
            for pra_frame in range(random.randint(30, 90)):
                Cross.draw()
                win.flip()

            # マスク（6 フレーム）→ 顔（1 フレーム、約 17 ミリ秒）→ マスク（6 フレーム）
            for pra_frame in range(6):
                Noise.draw()
                win.flip()

            Emotion_Face_pra.draw()
            win.flip()

            for pra_frame in range(6):
                Noise.draw()
                win.flip()

            # 評価する絵を 1 秒間表示する
            Target_Art_pra.draw()
            win.flip()
            core.wait(1)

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
                                           labels=task_A['labels'])
            while pra_scale.noResponse:
                for aes_frame in range(1):
                    pra_key = event.getKeys(keyList=['escape'])
                    if len(pra_key) != 0:
                        if pra_key[0] == 'escape':
                            quit_exp()
                    pra_scale.draw()
                    win.flip()

            pra_response_jud = pra_scale.getRating()
            pra_Rt_Aes.append(core.getTime() - pra_t1)
            pra_Resp_Aes.append(pra_response_jud)

            win.flip()

            # 回答がなければ 'None' と記録する
            if len(pra_Resp_Aes) == pra_a:
                pra_Resp_Aes.append('None')
                pra_Rt_Aes.append('None')
            pra_a = pra_a + 1
            event.Mouse(visible=False)

            # 空白: 30〜90 フレーム（約 500〜1500 ミリ秒）
            for pra_frame in range(random.randint(30, 90)):
                win.flip()

            csv_writer_pra.writerow([sub_info['subNum'], sub_info['gender'], sub_info['age'], sub_info['handedness'],
                                     task, block,
                                     pra_Art_ID[pra_trial], pra_Face_ID[pra_trial],
                                     pra_Emotion_Cond[pra_trial], pra_Art_Group[pra_trial],
                                     pra_Resp_Aes[pra_trial], pra_Rt_Aes[pra_trial],

                                     ])
        pra_Emotion_Cond.clear()
        pra_Art_Group.clear()
        pra_Resp_Aes.clear()
        pra_Rt_Aes.clear()
        pra_Face_ID.clear()
        pra_Art_ID.clear()


def cyc_A():
    pra_exp_A()
    event.clearEvents()
    pra_myMouse = event.Mouse(newPos=(0, -0.6))

    while True:

        while not (pra_myMouse.isPressedIn(pra_ins_left) or pra_myMouse.isPressedIn(pra_ins_right)):
            if pra_ins_left.contains(pra_myMouse):
                pra_ins_left.fillColor = 'red'
            elif pra_ins_right.contains(pra_myMouse):
                pra_ins_right.fillColor = 'red'
            else:
                pra_ins_left.fillColor = 'white'
                pra_ins_right.fillColor = 'white'

            pra_key = event.getKeys(keyList=['escape'])
            if len(pra_key) != 0:
                if pra_key[0] == 'escape':
                    quit_exp()

            pra_end.draw()
            pra_ins_left.draw()
            pra_ins_right.draw()
            text_pra_left.draw()
            text_pra_right.draw()
            win.setMouseVisible(True)
            win.flip()

        if pra_myMouse.isPressedIn(pra_ins_left, buttons=[0]):
            pra_exp_A()
        if pra_myMouse.isPressedIn(pra_ins_right, buttons=[0]):
            break


# 練習: 課題 B


def pra_exp_B():
    for pra_task in range(0, 1):
        pra_task_path = 'pattern/pra_pattern_E.csv'
        df_pra = pd.read_csv(pra_task_path)

        art_nub = list(range(1, 6))  # 練習用リストの 1〜5 行目
        face_nub = list(range(1, 6))

        task = task_B['code']
        block = int(1)

        # 練習 5 試行
        pra_a = 0
        for pra_trial in range(5):
            pra_x_id = random.choice(art_nub)
            art_nub.remove(pra_x_id)
            pra_face_x_id = random.choice(face_nub)
            face_nub.remove(pra_face_x_id)

            # 刺激リストから、この試行の情報を取り出す
            pra_Face_Path = df_pra.values[pra_face_x_id, 1]
            pra_Art_Path = df_pra.values[pra_x_id, 2]

            pra_Emotion_Cond.append(df_pra.values[pra_face_x_id, 3])
            pra_Art_Group.append(df_pra.values[pra_face_x_id, 4])
            pra_Face_ID.append(df_pra.values[pra_face_x_id, 5])
            pra_Art_ID.append(df_pra.values[pra_x_id, 6])

            Emotion_Face_pra = visual.ImageStim(win, image=pra_Face_Path)
            Target_Art_pra = visual.ImageStim(win, image=pra_Art_Path)


            event.Mouse(visible=False)
            # 注視点: 30〜90 フレーム（60 Hz で約 500〜1500 ミリ秒）
            for pra_frame in range(random.randint(30, 90)):
                Cross.draw()
                win.flip()

            # マスク（6 フレーム）→ 顔（1 フレーム、約 17 ミリ秒）→ マスク（6 フレーム）
            for pra_frame in range(6):
                Noise.draw()
                win.flip()

            Emotion_Face_pra.draw()
            win.flip()

            for pra_frame in range(6):
                Noise.draw()
                win.flip()

            # 評価する絵を 1 秒間表示する
            Target_Art_pra.draw()
            win.flip()
            core.wait(1)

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
                                           labels=task_B['labels'])
            while pra_scale.noResponse:
                for aes_frame in range(1):
                    pra_key = event.getKeys(keyList=['escape'])
                    if len(pra_key) != 0:
                        if pra_key[0] == 'escape':
                            quit_exp()
                    pra_scale.draw()
                    win.flip()

            pra_response_jud = pra_scale.getRating()
            pra_Rt_Aes.append(core.getTime() - pra_t1)
            pra_Resp_Aes.append(pra_response_jud)

            win.flip()

            # 回答がなければ 'None' と記録する
            if len(pra_Resp_Aes) == pra_a:
                pra_Resp_Aes.append('None')
                pra_Rt_Aes.append('None')
            pra_a = pra_a + 1
            event.Mouse(visible=False)

            # 空白: 30〜90 フレーム（約 500〜1500 ミリ秒）
            for pra_frame in range(random.randint(30, 90)):
                win.flip()

            csv_writer_pra.writerow([sub_info['subNum'], sub_info['gender'], sub_info['age'], sub_info['handedness'],
                                     task, block,
                                     pra_Art_ID[pra_trial], pra_Face_ID[pra_trial],
                                     pra_Art_Group[pra_trial], pra_Emotion_Cond[pra_trial],
                                     pra_Resp_Aes[pra_trial], pra_Rt_Aes[pra_trial],
                                     ])

        pra_Emotion_Cond.clear()
        pra_Art_Group.clear()
        pra_Resp_Aes.clear()
        pra_Rt_Aes.clear()
        pra_Face_ID.clear()
        pra_Art_ID.clear()


def cyc_B():
    pra_exp_B()
    event.clearEvents()
    pra_myMouse = event.Mouse(newPos=(0, -0.6))

    while True:
        while not (pra_myMouse.isPressedIn(pra_ins_left) or pra_myMouse.isPressedIn(pra_ins_right)):
            if pra_ins_left.contains(pra_myMouse):
                pra_ins_left.fillColor = 'red'
            elif pra_ins_right.contains(pra_myMouse):
                pra_ins_right.fillColor = 'red'
            else:
                pra_ins_left.fillColor = 'white'
                pra_ins_right.fillColor = 'white'

            pra_key = event.getKeys(keyList=['escape'])
            if len(pra_key) != 0:
                if pra_key[0] == 'escape':
                    quit_exp()

            pra_end.draw()
            pra_ins_left.draw()
            pra_ins_right.draw()
            text_pra_left.draw()
            text_pra_right.draw()
            win.setMouseVisible(True)
            win.flip()

        if pra_myMouse.isPressedIn(pra_ins_left, buttons=[0]):
            pra_exp_B()
        if pra_myMouse.isPressedIn(pra_ins_right, buttons=[0]):
            break


# 1 つ目の課題: 説明と練習
if pattern_num == 1:
    myMouse = event.Mouse(newPos=(0, -0.6))
    while not (myMouse.isPressedIn(ins_1)):
        if ins_1.contains(myMouse):
            ins_1.fillColor = 'red'
        else:
            ins_1.fillColor = 'white'

        A_instruction.draw()
        ins_1.draw()
        text_ins.draw()
        win.flip()
    win.flip()

    # 練習の開始画面
    event.Mouse(visible=False)
    pra_start.draw()
    win.flip()
    core.wait(2)

    # 練習
    cyc_A()

if pattern_num == 2:
    myMouse = event.Mouse(newPos=(0, -0.6))
    while not (myMouse.isPressedIn(ins_1)):
        if ins_1.contains(myMouse):
            ins_1.fillColor = 'red'
        else:
            ins_1.fillColor = 'white'

        A_instruction.draw()
        ins_1.draw()
        text_ins.draw()
        win.flip()
    win.flip()

    # 練習の開始画面
    event.Mouse(visible=False)
    pra_start.draw()
    win.flip()
    core.wait(2)

    # 練習
    cyc_A()

if pattern_num == 3:
    myMouse = event.Mouse(newPos=(0, -0.6))
    while not (myMouse.isPressedIn(ins_1)):
        if ins_1.contains(myMouse):
            ins_1.fillColor = 'red'
        else:
            ins_1.fillColor = 'white'

        B_instruction.draw()
        ins_1.draw()
        text_ins.draw()
        win.flip()
    win.flip()

    # 練習の開始画面
    event.Mouse(visible=False)
    pra_start.draw()
    win.flip()
    core.wait(2)

    # 練習
    cyc_B()

if pattern_num == 4:
    myMouse = event.Mouse(newPos=(0, -0.6))
    while not (myMouse.isPressedIn(ins_1)):
        if ins_1.contains(myMouse):
            ins_1.fillColor = 'red'
        else:
            ins_1.fillColor = 'white'

        B_instruction.draw()
        ins_1.draw()
        text_ins.draw()
        win.flip()
    win.flip()

    # 練習の開始画面
    event.Mouse(visible=False)
    pra_start.draw()
    win.flip()
    core.wait(2)

    # 練習
    cyc_B()


task_num = int(sub_info['task'])

# 本課題の開始画面
event.Mouse(visible=False)
exp_start.draw()
win.flip()
core.wait(2)

# 課題 1 から始めれば両方、課題 2 から始めれば課題 2 だけを行う
for run in range(3 - task_num):
    # 2 つ目の課題: 説明と練習
    block_num = 1
    if task_num == 2:
        if pattern_num == 1:
            myMouse = event.Mouse(newPos=(0, -0.6))
            while not (myMouse.isPressedIn(ins_1)):
                if ins_1.contains(myMouse):
                    ins_1.fillColor = 'red'
                else:
                    ins_1.fillColor = 'white'

                B_instruction.draw()
                ins_1.draw()
                text_ins.draw()
                win.flip()
            win.flip()

            # 練習の開始画面
            event.Mouse(visible=False)
            pra_start.draw()
            win.flip()
            core.wait(2)

            # 練習
            cyc_B()

            # 本課題の開始画面
            event.Mouse(visible=False)
            exp_start.draw()
            win.flip()
            core.wait(2)

        if pattern_num == 2:
            myMouse = event.Mouse(newPos=(0, -0.6))
            while not (myMouse.isPressedIn(ins_1)):
                if ins_1.contains(myMouse):
                    ins_1.fillColor = 'red'
                else:
                    ins_1.fillColor = 'white'

                B_instruction.draw()
                ins_1.draw()
                text_ins.draw()
                win.flip()
            win.flip()

            # 練習の開始画面
            event.Mouse(visible=False)
            pra_start.draw()
            win.flip()
            core.wait(2)

            # 練習
            cyc_B()

            # 本課題の開始画面
            event.Mouse(visible=False)
            exp_start.draw()
            win.flip()
            core.wait(2)

        if pattern_num == 3:
            myMouse = event.Mouse(newPos=(0, -0.6))
            while not (myMouse.isPressedIn(ins_1)):
                if ins_1.contains(myMouse):
                    ins_1.fillColor = 'red'
                else:
                    ins_1.fillColor = 'white'

                A_instruction.draw()
                ins_1.draw()
                text_ins.draw()
                win.flip()
            win.flip()

            # 練習の開始画面
            event.Mouse(visible=False)
            pra_start.draw()
            win.flip()
            core.wait(2)

            # 練習
            cyc_A()

            # 本課題の開始画面
            event.Mouse(visible=False)
            exp_start.draw()
            win.flip()
            core.wait(2)

        if pattern_num == 4:
            myMouse = event.Mouse(newPos=(0, -0.6))
            while not (myMouse.isPressedIn(ins_1)):
                if ins_1.contains(myMouse):
                    ins_1.fillColor = 'red'
                else:
                    ins_1.fillColor = 'white'

                A_instruction.draw()
                ins_1.draw()
                text_ins.draw()
                win.flip()
            win.flip()

            # 練習の開始画面
            event.Mouse(visible=False)
            pra_start.draw()
            win.flip()
            core.wait(2)

            # 練習
            cyc_A()

            # 本課題の開始画面
            event.Mouse(visible=False)
            exp_start.draw()
            win.flip()
            core.wait(2)

    event.Mouse(visible=False)

    # 3 ブロック
    for block in range(3):
        # ブロックの開始画面
        block_pic_path = ('pic_instr/Block' + str(block_num) + '.png')
        block_ins = visual.ImageStim(win, image=block_pic_path)
        event.Mouse(visible=False)
        block_ins.draw()
        win.flip()
        core.wait(1)

        a = 0
        # 1 ブロック 60 試行
        for trial in range(60):
            if task_num == 1:
                if block_num == 1:
                    art_x_id = random.choice(task1_Block1_stimuli60)
                    task1_Block1_stimuli60.remove(art_x_id)
                if block_num == 2:
                    art_x_id = random.choice(task1_Block2_stimuli60)
                    task1_Block2_stimuli60.remove(art_x_id)
                if block_num == 3:
                    art_x_id = random.choice(task1_Block3_stimuli60)
                    task1_Block3_stimuli60.remove(art_x_id)

                if art_x_id < 91:
                    face_x_id = random.choice(list_task1_PositiveFace_number)  # ポジティブ条件: 笑顔
                    list_task1_PositiveFace_number.remove(face_x_id)
                else:
                    face_x_id = random.choice(list_task1_NeutralFace_number)  # 中性条件: 無表情の顔
                    list_task1_NeutralFace_number.remove(face_x_id)

            # 課題 2 の刺激
            if task_num == 2:
                if block_num == 1:
                    art_x_id = random.choice(task2_Block1_stimuli60)
                    task2_Block1_stimuli60.remove(art_x_id)

                if block_num == 2:
                    art_x_id = random.choice(task2_Block2_stimuli60)
                    task2_Block2_stimuli60.remove(art_x_id)

                if block_num == 3:
                    art_x_id = random.choice(task2_Block3_stimuli60)
                    task2_Block3_stimuli60.remove(art_x_id)

                if art_x_id < 271:
                    face_x_id = random.choice(list_task2_PositiveFace_number)  # ポジティブ条件: 笑顔
                    list_task2_PositiveFace_number.remove(face_x_id)
                else:
                    face_x_id = random.choice(list_task2_NeutralFace_number)  # 中性条件: 無表情の顔
                    list_task2_NeutralFace_number.remove(face_x_id)

            # 刺激リストから、この試行の情報を取り出す
            Face_Path = df.values[face_x_id, 1]
            Target_Path = df.values[art_x_id, 2]
            Target_Set.append(df.values[art_x_id, 3])
            Emotion_Cond.append(df.values[art_x_id, 4])

            Face_ID.append(df.values[face_x_id, 5])
            Art_ID.append(df.values[art_x_id, 6])
            Task.append(task_code[df.values[art_x_id, 8]])

            Emotion_Face = visual.ImageStim(win, image=Face_Path)
            Target_Art = visual.ImageStim(win, image=Target_Path)

            # 注視点: 30〜90 フレーム（60 Hz で約 500〜1500 ミリ秒）
            for frame in range(random.randint(30, 90)):
                Cross.draw()
                win.flip()

            # マスク（6 フレーム、約 100 ミリ秒）→ 顔（1 フレーム、約 17 ミリ秒）→ マスク（6 フレーム、約 100 ミリ秒）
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

            # 評価の目盛り: パターンと課題の番号から、課題 A か課題 B かを決める
            t1 = core.getTime()
            if pattern_num == 1 and task_num == 1 or pattern_num == 2 and task_num == 1 \
                    or pattern_num == 3 and task_num == 2 or pattern_num == 4 and task_num == 2:

                low = 0
                high = 100
                markerStart = 100
                scale_length = 1.5

                scale = visual.RatingScale(win, low=low, high=high, precision=1, marker='triangle', markerColor='red',
                                           showValue=False,
                                           markerStart=markerStart, size=scale_length, pos=(0.0, 0.0), tickHeight=0,
                                           textSize=0.8,
                                           acceptText='決定', scale='',
                                           labels=task_A['labels'])
                while scale.noResponse:
                    for aes_frame in range(1):
                        key = event.getKeys(keyList=['escape'])
                        if len(key) != 0:
                            if key[0] == 'escape':
                                quit_exp()
                        scale.draw()
                        win.flip()

                response_jud = scale.getRating()
                Rt_Aes.append(core.getTime() - t1)
                if response_jud is None:
                    Resp_Aes.append("None")
                else:
                    Resp_Aes.append(response_jud)
                event.Mouse(visible=False)
                win.flip()

            else:
                low = 0
                high = 100
                markerStart = 100
                scale_length = 1.5

                scale = visual.RatingScale(win, low=low, high=high, precision=1, marker='triangle', markerColor='red',
                                           showValue=False,
                                           markerStart=markerStart, size=scale_length, pos=(0.0, 0.0), tickHeight=0,
                                           textSize=0.8,
                                           acceptText='決定', scale='',
                                           labels=task_B['labels'])
                while scale.noResponse:
                    for aes_frame in range(1):
                        key = event.getKeys(keyList=['escape'])
                        if len(key) != 0:
                            if key[0] == 'escape':
                                quit_exp()
                        scale.draw()
                        win.flip()

                response_jud = scale.getRating()
                Rt_Aes.append(core.getTime() - t1)
                if response_jud is None:
                    Resp_Aes.append("None")
                else:
                    Resp_Aes.append(response_jud)
                event.Mouse(visible=False)
                win.flip()

            # 回答がなければ 'None' と記録する
            if len(Resp_Aes) == a:
                Resp_Aes.append('None')
                Rt_Aes.append('None')
            a = a + 1
            event.Mouse(visible=False)

            # 空白: 30〜90 フレーム（約 500〜1500 ミリ秒）
            for frame in range(random.randint(30, 90)):
                win.flip()

            csv_writer.writerow([sub_info['subNum'], sub_info['gender'], sub_info['age'], sub_info['handedness'],
                                 Task[trial], block_num, Art_ID[trial], Face_ID[trial],
                                 Target_Set[trial], Emotion_Cond[trial],
                                 Resp_Aes[trial], Rt_Aes[trial],

                                 ])

        Target_Set.clear()
        Emotion_Cond.clear()
        Resp_Aes.clear()
        Rt_Aes.clear()
        Art_ID.clear()
        Face_ID.clear()
        Task.clear()

        # 課題 2 が終わったら終了
        block_num = block_num + 1
        if task_num == 2 and block_num > 3:
            break

        # 課題 1 が終わったら、課題 1 の終了画面を出す
        if task_num == 1 and block_num > 3:
            task1_end.draw()
            win.flip()
            keys = event.waitKeys(keyList=['1', 'escape'])
            if 'escape' in keys:
                quit_exp()

        # それ以外は休憩画面を出す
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

    task_num = task_num + 1

# 終了画面
task2_end.draw()
win.flip()
event.waitKeys(keyList=['escape'])  # 実験者が Esc キーを押して終了する

# ファイルと画面を閉じる
data_file.close()
data_file_pra.close()
win.close()
print('Succeed!')
