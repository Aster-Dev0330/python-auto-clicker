# clicker_logic.py

import numpy as np
import pyautogui
import cv2
import os
from config import TARGET_IMAGE_FILENAME, CONFIDENCE_LEVEL

def find_and_click(image_path: str = TARGET_IMAGE_FILENAME) -> bool:
    """
    指定された画像を探し、見つかったらその中央をクリックする。

    :param image_path: 検索対象の画像ファイルパス
    :return: 成功した場合は True、失敗した場合は False
    """
    # config.pyで設定したファイル名を使用　絶対パスの作成
    script_dir = os.path.dirname(os.path.abspath(__file__))
    full_path = os.path.join("assets", image_path)
    full_path = os.path.join(script_dir, full_path)

    try:
        #デスクトップ全体をスクショ・色変換
        img_screenshot = pyautogui.screenshot()
        new_image = np.array(img_screenshot, dtype=np.uint8)
        new_image = cv2.cvtColor(new_image, cv2.COLOR_BGR2RGB) #色変換
        #ターゲット情報取得
        target_img = _SetTargetImageArray()
        
        # スクリーンショット画像から物体検出
        result = cv2.matchTemplate(new_image, target_img, cv2.TM_CCORR_NORMED)

        if result:
            pass
        else:
            pass






        # デスクトップ全体から画像を探す
        image_location = pyautogui.locateOnScreen(full_path, confidence=CONFIDENCE_LEVEL)
        
        if image_location:
            # 画像が見つかった場合、その領域の中央座標を取得してクリック
            center_x, center_y = pyautogui.center(image_location)
            pyautogui.click(center_x, center_y)
            return True, f"画像を見つけ、座標 ({center_x}, {center_y}) をクリックしました。"
        else:
            return False, f"デスクトップ上で画像 '{image_path}' が見つかりませんでした。"

    except pyautogui.ImageNotFoundException:
        # locateOnScreen() の呼び出し自体でファイルが見つからない場合に発生
        return False, f"画像ファイル '{full_path}' が見つからないか、処理に失敗しました。"
    except Exception as e:
        return False, f"予期せぬエラーが発生しました: {e}"
    

def _SetTargetImageArray(target_path: str = TARGET_IMAGE_FILENAME):

    script_dir = os.path.dirname(os.path.abspath(__file__))
    target_image_file = os.path.join("assets", target_path)
    target_image_fullPath = os.path.join(script_dir, target_image_file)
    
    
    # 1. ファイルをバイナリ（生のデータ）として読み込む
    try:
        target_file_data = np.fromfile(target_image_fullPath, dtype=np.uint8)
    except FileNotFoundError:
        print(f"エラー: ファイルが見つかりません: {target_image_fullPath}")
        exit()

    # 2. OpenCVでデコードする (この段階ではパスの文字コード問題は関係ない)
    target_image = cv2.imdecode(target_file_data, cv2.IMREAD_UNCHANGED)

    if target_image is None:
        print("エラー: imdecodeで画像化に失敗しました。ファイルが壊れている可能性があります。")
    else:
        print("画像を読み込みました。")
    
    #色変換
    target_image = cv2.cvtColor(target_image, cv2.COLOR_BGR2RGB)

    return target_image