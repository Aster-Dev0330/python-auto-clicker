import numpy as np
import pyautogui
import cv2
import matplotlib.pyplot as plt
import os


if __name__ == "__main__":

    img_screenshot = pyautogui.screenshot()

    # 1. スクリプトが格納されているディレクトリのパスを取得
    script_dir = os.path.dirname(os.path.abspath(__file__))

    # 2. 画像ファイルへの相対パスを指定
    new_image_file = "assets/new_img.png"
    target_image_file = "assets/target_image.png"  #ターゲット画像

    # 3. 絶対パスを構築
    new_image_path = os.path.join(script_dir, new_image_file)
    target_image_path = os.path.join(script_dir, target_image_file)

    #------------------------------------------------------
    new_image = np.array(img_screenshot, dtype=np.uint8)

    print(new_image)

    new_image = cv2.cvtColor(new_image, cv2.COLOR_BGR2RGB) #色変換

    cv2.imwrite(new_image_path, new_image)

    template = cv2.imread('src\\assets\\target_image.png')
    cv2.imwrite('src\\assets\\target_image_test.png', template)



    # 1. ファイルをバイナリ（生のデータ）として読み込む
    try:
        target_file_data = np.fromfile(target_image_path, dtype=np.uint8)
    except FileNotFoundError:
        print(f"エラー: ファイルが見つかりません: {target_image_path}")
        exit()

    # 2. OpenCVでデコードする (この段階ではパスの文字コード問題は関係ない)
    target_image = cv2.imdecode(target_file_data, cv2.IMREAD_UNCHANGED)

    if target_image is None:
        print("エラー: imdecodeで画像化に失敗しました。ファイルが壊れている可能性があります。")
    else:
        print("画像を読み込みました。")
    
    print(target_image)


    # テンプレート画像の取得
    target_image = cv2.cvtColor(target_image, cv2.COLOR_BGR2RGB) #色変換

    # スクリーンショット画像から物体検出
    result = cv2.matchTemplate(new_image, target_image, cv2.TM_CCORR_NORMED)

    # 検出結果の最大値を取得
    min_val, max_val, min_loc, max_loc = cv2.minMaxLoc(result)

    # スクリーンショット内のテンプレート位置を計算
    h, w, _ = target_image.shape
    top_left = max_loc
    bottom_right = (top_left[0] + w, top_left[1] + h)



    image_location = pyautogui.locateOnScreen('src\\assets\\target_image.png', confidence=0.7)




    # スクリーンショット内にテンプレート位置を長方形で描画
    cv2.rectangle(new_image, top_left, bottom_right, (255, 255, 0), 2)

    # 画像保存
    cv2.imwrite('src/assets/new_Targeting_img.png' , new_image)