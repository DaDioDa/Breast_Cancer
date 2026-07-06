Best Weight透過連結下載  
[Best Weights Google Drive](https://drive.google.com/file/d/1muGQ_g1spHj3lXWunb2oImn-3v5xppXv/view?usp=sharing)

Repository並未上傳jpeg與csv資料夾。  
[CBIS-DDSM: Breast Cancer Image Dataset](https://www.kaggle.com/datasets/awsaf49/cbis-ddsm-breast-cancer-image-dataset/data)

# 摘要
本測驗規劃一個乳腺腫瘤診斷流程，核心採用經ResNet34預訓練權重優化之U-Net架構，以確保醫學影像中病灶邊緣資訊的精確還原與診斷效能。結果顯示，模型在測試集上達到的最高Dice為0.4143，FPR為0.00724，保持約0.63的Recall，證實模型具備特徵擷取能力。目前受限於影像解析度壓縮的訓練瓶頸，可以改善的部分為Patch Image或是Sliding Window等使用高解析度作為模型Input的方式以提升細節判讀精度。

# Method
採用U-Net作為核心分割架構，該架構在醫療影像分析領域已被廣泛證實具備優異的特徵還原與空間資訊保留能力。在編碼器選型上，本次測驗使用ResNet34作為Backbone，在推理速度與硬體顯存需求上本次運算資源。測驗使用了segmentation_models_pytorch與MONAI框架。

本測驗規劃一個乳腺影像化分割與分類流程，架構分為影像分割、區域擷取與分類三個核心階段。首先，流程運用分割模型對乳腺影像進行處理，以定位並確認病灶之存在。隨後，根據分割結果進行病灶區域的裁切。最後，模型針對局部影像執行多任務分類，同時預測病灶類型鈣化或腫塊及病理特徵良性或惡性。透過觀察資料集架構發現，該流程與資料集的結構吻合。基於目前計算資源的限制，本階段實作將先行聚焦於影像分割任務之模型訓練。


# Data Preprocessing & Strategy
資料處理階段採用ScaleIntensityRangePercentilesd進行強度正規化，剔除極端像素值緩解雜訊影響。執行包含水平翻轉、隨機旋轉與高斯模糊等空間增強。在損失函數方面，選用DiceCELoss，結合Cross Entropy快速收斂特性與Dice Loss優化重疊區域精準度。環境配置4060GPU，512x512的解析度輸入，Batch Size為16，總計進行40個Epoch迭代。
![](results\training_curve.png)

# Evaluation & Error Analysis
![](results\metrics.png)
模型展現了從乳房攝影影像中擷取特徵的能力，低FPR說明模型並非盲目猜測背景，確實有依照特徵區分健康與病灶組織。召回率保持0.6以上證明了模型確實抓取到了腫瘤的空間與結構特徵。

儘管模型表現出了良好的潛力，但整體Dice與IoU偏低，此限制主要源於資料預處理階段的原圖被壓縮至512x512像素。降解析度導致了細節資料缺失以及壓縮

![](results\1.png)
![](results\2.png)
![](results\3.png)

## 改進方向
改進方向可以從Patch-based approach或是Sliding Window方面進行嘗試，在記憶體負荷得下的前提以高解析度原圖進行訓練。此外，可以進行Multi-class segmentation的嘗試，將現有的二分類標籤調整為背景、Mass、Calc三類，使分割模型在偵測邊緣的同時，直接完成病灶類型的分類。


